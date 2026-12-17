// Company facts and site-wide settings, in one place. A value in {{braces}} is a visible placeholder until the owner
// sends the real one (docs/decisions.md, round 2): never replace a placeholder with a guess (CLAUDE.md, hard rule 4).
// The domain lives in astro.config.mjs (`site`).

// The launch gate. false: every page says noindex and robots.txt blocks crawlers. Set it to true only when the EPAL
// licence certificate exists and the launch blockers in docs/decisions.md are cleared (CLAUDE.md, hard rule 2).
export const LAUNCHED = false;

export const SITE = {
  name: 'Pallet Euro Packaging',
  legalName: 'Pallet-Euro Packaging LLP', // registered name, with the hyphen (owner, 2026-11-27); the logo shows "Pallet Euro"
  lang: 'en-IN',
  locale: 'en_IN',
  // contact details from the owner (2026-12-17). Every number takes calls and WhatsApp; the first is the main one.
  address: 'Sy. No. 18/1, Kasaba Hobli, K. Kempalinganahalli, Nelamangala Town, Bangalore, Karnataka 562123',
  addressParts: { street: 'Sy. No. 18/1, Kasaba Hobli, K. Kempalinganahalli', locality: 'Nelamangala', region: 'Karnataka', postalCode: '562123', country: 'IN' },
  phone: '+91 98455 56286',
  phones: ['+91 98455 56286', '+91 94483 77035', '+91 98441 24014'],
  whatsapp: '919845556286', // digits with the country code, for wa.me links
  // one address per job (Claude's proposal, #207): sales on every page a buyer acts on; info for everything else;
  // accounts for invoices and payments (Contact page only); enquiry forwards to sales; finance stays off the site
  email: 'sales@palleteuro.com',
  emails: { sales: 'sales@palleteuro.com', info: 'info@palleteuro.com', accounts: 'accounts@palleteuro.com' },
};

// the four domains the company owns (owner, 2026-12-17). palleteuro.com is the site; the other three should redirect
// to it (301) so their visitors and any links they earn count for the one site (#208)
export const DOMAINS = { main: 'palleteuro.com', others: ['palleteuro.in', 'europallet.in', 'epalpallet.com'] };

export const QUOTE_HREF = '/contact/';

export const NAV = [
  { href: '/products/', label: 'Products' },
  { href: '/certifications/', label: 'Certifications' },
  { href: '/about/', label: 'About' },
  { href: '/contact/', label: 'Contact' },
];

export const FOOTER_NAV = [...NAV.slice(0, 2), { href: '/guides/', label: 'Guides' }, ...NAV.slice(2), { href: '/privacy/', label: 'Privacy' }];

export const isPlaceholder = (v: string) => v.startsWith('{{');
/** tel: link for a number written as '+91 98455 56286' */
export const telHref = (n: string = SITE.phone) => 'tel:' + n.replace(/[^\d+]/g, '');
/** WhatsApp chat with the main number, the message already typed (the buyer only presses send) */
export const whatsappHref = (text = 'Hello Pallet Euro, I would like a quote for pallets.') =>
  `https://wa.me/${SITE.whatsapp}${text ? '?text=' + encodeURIComponent(text) : ''}`;
export const mailHref = (to: string = SITE.email, subject?: string) => 'mailto:' + to + (subject ? '?subject=' + encodeURIComponent(subject) : '');
/** the factory on Google Maps: a search for the address (a link, so nothing heavy loads on the page). Switch it to the
 *  Google Business Profile's own link once the profile exists. */
export const mapHref = () => 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(SITE.address);
