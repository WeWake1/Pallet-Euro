// schema.org data for the head (JSON-LD). Pallet Euro stands alone: no sameAs, parentOrganization or any other link
// to another company (CLAUDE.md, hard rule 1). Only facts that exist go in: the address, numbers and emails came from
// the owner on 2026-12-17; the founding date and opening hours wait until they are sent.
import { SITE } from '../data/site';

/** the factory as a schema.org PostalAddress */
export const postalAddress = () => ({
  '@type': 'PostalAddress',
  streetAddress: SITE.addressParts.street,
  addressLocality: SITE.addressParts.locality,
  addressRegion: SITE.addressParts.region,
  postalCode: SITE.addressParts.postalCode,
  addressCountry: SITE.addressParts.country,
});

const at = (site: URL, path: string) => new URL(path, site).href;

export function organization(site: URL) {
  return {
    '@type': 'Organization',
    '@id': at(site, '/#organization'),
    name: SITE.name,
    legalName: SITE.legalName,
    url: at(site, '/'),
    logo: at(site, '/favicon.svg'), // the four-bar small cut; a full logo file can replace it
    address: postalAddress(),
    telephone: SITE.phone,
    email: SITE.emails.info,
    contactPoint: [
      { '@type': 'ContactPoint', contactType: 'sales', telephone: SITE.phone, email: SITE.emails.sales, areaServed: 'IN' },
      { '@type': 'ContactPoint', contactType: 'billing support', email: SITE.emails.accounts },
    ],
  };
}

export function website(site: URL) {
  return {
    '@type': 'WebSite',
    '@id': at(site, '/#website'),
    name: SITE.name,
    url: at(site, '/'),
    inLanguage: SITE.lang,
    publisher: { '@id': at(site, '/#organization') },
  };
}
