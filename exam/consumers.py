import json
from channels.db import database_sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer

from company.authorization import companies_manageable_by


@database_sync_to_async
def actor_can_join_company_room(actor, room_name):
    return companies_manageable_by(actor).filter(user__username=room_name).exists()


class VideoConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        actor = self.scope.get('user')
        if actor is None or not actor.is_authenticated:
            await self.close(code=4401)
            return

        self.room_name = self.scope['url_route']['kwargs']['v_name']
        if not await actor_can_join_company_room(actor, self.room_name):
            await self.close(code=4403)
            return

        self.room_group_name = f'video_{self.room_name}'
        try:
            await self.channel_layer.group_add(
                self.room_group_name,
                self.channel_name
            )
            self.joined_authorized_group = True
        except Exception:
            await self.close()  # Close the connection on error
            return

        await self.accept()
        
    async def disconnect(self,close_code):
        #Leave room group
        try:
            if getattr(self, 'joined_authorized_group', False):
                await self.channel_layer.group_discard(
                    self.room_group_name,
                    self.channel_name
                )
        except Exception:
            pass
    
    # Receive message from WebSocket
    async def receive(self, text_data):
        if not getattr(self, 'joined_authorized_group', False):
            await self.close(code=4403)
            return
        try:
            # Send Message to room group
            await self.channel_layer.group_send(
                self.room_group_name,
                {
                    'type' : 'video_message',
                    'message' : text_data,
                }
            )
        except Exception:
            await self.close()  # Close the connection on error

    
    #Receive message from room group
    async def video_message(self,event):
        try:
            message = event['message']

            # Send message to WebSocket
            await self.send(text_data=json.dumps({
                'message':message
            }))
        except Exception:
            await self.close()  # Close the connection on error
