export type NamedResource = {
  id: number;
  name: string;
};

export type CurrentCompany = {
  id: number;
  company_name: string;
  name: string;
  last_name: string;
  identification: string;
  identification_type: string;
  phone: string;
  address: string;
  country: NamedResource;
  province: NamedResource;
  city: NamedResource;
  membership: NamedResource;
  enable_custom_signature: boolean;
  custom_signature_text: string | null;
  registration_date: string | null;
  date_updated: string | null;
  enabled: boolean;
};
