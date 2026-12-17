# DigitalVault — storefront and publishing kit

## Start here (Windows / VS Code)

1. Extract the ZIP. Open the **site/** folder and double-click **index.html** to see your website. It does not need a server, database, framework, package installation, or a new payment gateway.
2. The real public Gumroad listing and checkout for The Ultimate Facebook Monetization Guide are connected. The $9.99 price and one-item checkout were verified on December 17, 2026. Your public Gumroad store was found at **https://digiitalvault.gumroad.com/** (two i's in the username).
3. The Facebook Creator Premium Bundle and Winter Wallpaper Prompt Bundle are prepared as Coming Soon because their purchase links were not available at packaging time. Their real file contents were checked. They do not have fake checkout buttons or estimated prices.
4. Your official support email, custom domain, and Google publisher ID are not configured. Add them when you have them.
5. Only files in **site/** should go on public hosting. **Never upload your paid eBook, private bundle ZIPs, banking details, source config with any future secrets, or Gumroad API tokens to a public host.** The public site includes cover/preview graphics but no paid files or full prompt collections.

## Publish your website

This static site works with ordinary web hosting, a static hosting service, or an existing domain. Cloudflare Pages Direct Upload is one option (Cloudflare now also offers Workers Static Assets for new projects).

### Cloudflare Pages Direct Upload

- Open the Cloudflare dashboard, then Workers & Pages.
- Create a Pages project using Direct Upload / the drag-and-drop option, if available for your account.
- Upload the **contents of site/** (or a ZIP containing those contents at the root). Do not upload the full project ZIP as-is. The index.html file must be at the website root.
- Preview the generated hosting URL and test each product link.
- In the Pages project, open **Custom domains → Set up a custom domain**. Follow the DNS instructions for your own domain. An apex domain may require Cloudflare nameservers; a subdomain may use a CNAME. Keep existing email DNS records intact and verify HTTPS.
- You can also upload the files to any commercially suitable static host or your own host's public web directory.

Official docs:
- https://developers.cloudflare.com/pages/get-started/direct-upload/
- https://developers.cloudflare.com/pages/configuration/custom-domains/

**Note about GitHub Pages:** GitHub's current additional-product terms do not allow free Pages hosting primarily for running an online business or e-commerce site. You can keep the source in a private GitHub repository and deploy it to a suitable commercial/static hosting provider, but do not rely on GitHub Pages itself for this storefront.
https://docs.github.com/en/site-policy/github-terms/github-terms-for-additional-products-and-features

## Update products or the domain

The generated website is plain HTML/CSS/JavaScript. Use the included small Python 3 site builder to keep all pages consistent; it does not install third-party packages or access the internet.

1. Open the project folder in VS Code. Open **config.json**.
2. Set the fields to your verified real values:
   - `domain`: your actual HTTPS website origin with no trailing slash, e.g. `https://yourdomain.example` (illustrative only).
   - `support_email`: your public support address. The contact page currently uses Gumroad order support instead of an invented email.
   - `gumroad_store`: your current public Gumroad storefront if you change your username.
3. To activate an existing product, change its `status` from `coming-soon` to `available`; set `url` to its verified HTTPS Gumroad product page, and set `price` to its actual current display price (or leave it blank to show “Price on Gumroad”). Set `checkout` to a verified direct checkout link if you have one; otherwise leave it blank and the Buy button opens the correct product listing. Check that the product really is published and purchasable.
4. For new products, duplicate a product object, give it a unique lowercase hyphenated id, update real contents, and place a properly licensed product preview in **site/assets/**. Fill its image width and height. New product detail pages are generated automatically.
5. Run one of these commands in the project folder, depending on your Python installation:

```powershell
py -3 build.py
```

or

```powershell
python build.py
```

6. Reopen site/index.html and upload the updated site/ folder. All products are embedded in static HTML, so visitors and crawlers do not need JavaScript to read them. Do not edit the generated pages directly unless you intend to maintain them manually; a rebuild overwrites generated HTML.

To edit editorial articles, update **content/guide-content.json**. The included four guides are original drafts that you should review, maintain and supplement with your own experience, testing, examples and useful content.

## Google AdSense preparation and application

This website is **prepared for a future application**, not certified, approved, or guaranteed to qualify. An e-commerce template or a parked domain is not sufficient by itself. Google requires useful original content, a good experience, compliance with its policies and the ability to access the site's HTML. The applicant must meet age and other account requirements.

Before applying:

- Register a domain you control; configure hosting, HTTPS, the real canonical origin, and a working support contact.
- Review and personalize the About, Contact, Privacy, Terms and Delivery/Refund pages for your business, actual hosting/logging, any future analytics or advertising, and the product's real policy and local legal obligations. Add the business/operator identification appropriate to your situation. The supplied wording is a starting point, not legal advice.
- Publish a real useful site, not just marketing content. The four substantial educational guides are included as a starting editorial section. Add original posts with genuine helpful examples, evidence and practical experience. Avoid copied articles, fabricated testimonials, duplicate low-value pages and mass-generated filler. There is no guaranteed post count or traffic threshold.
- Review the site on mobile and desktop. Ensure every available product, help link and FAQ works; forthcoming products must remain non-purchasable until verified.
- In AdSense, add your actual website domain to Sites. Copy the verification information Google supplies. The builder supports the official account meta tag and ads.txt method:
  1. Find your genuine publisher ID in AdSense, formatted `pub-` followed by 16 digits.
  2. In config.json, set `adsense_publisher_id` to that ID (not someone else's ID; never use dummy values).
  3. Set the real `domain` and run the builder.
  4. The builder writes the account meta tag into every HTML head, valid `site/ads.txt` at the root, canonical tags, Open Graph URLs, and `sitemap.xml`. It updates robots.txt to point at the sitemap. With the domain or ID blank, it intentionally does not publish fake sitemap URLs or a fake ads.txt publisher line. See the examples outside the public folder.
  5. Deploy, verify https://YOUR-REAL-DOMAIN/ads.txt, choose the corresponding verification method in the AdSense dashboard, and request Google's review.
- The default build loads **no ads and no Google tracking script**. If Google requests the JavaScript verification snippet rather than the meta tag, use exactly the code AdSense supplies and follow Google’s consent requirements. Do not add random third-party scripts.
- Only after Google approves the actual site and you have configured the applicable privacy and consent requirements, enable ads through the AdSense dashboard. Configure a Google-certified CMP integrated with the TCF where required, including the EEA, UK and Switzerland; Google's Privacy & messaging tools are one option. A simple theme selector or cookie notice is not a CMP. Review other applicable regional requirements too.
- Add the real AdSense ad code as instructed by Google and configure page exclusions for checkout links, contact, policy, error and other low-value pages. Start with well-written guide articles. Do not place ads next to or mimic Buy Now buttons, encourage ad clicks, or click your own ads. Keep the layout readable.
- Update privacy disclosures to reflect the services actually enabled. Rebuild and validate again after changing scripts.

Official Google resources:
- Eligibility: https://support.google.com/adsense/answer/9724
- Page quality and navigation: https://support.google.com/adsense/answer/7299563
- Adding a site and verifying it: https://support.google.com/adsense/answer/12169212
- Ads.txt: https://support.google.com/adsense/answer/12171244
- Privacy disclosures: https://support.google.com/publisherpolicies/answer/10437794
- Certified CMP requirements: https://support.google.com/adsense/answer/13554116
- Auto ads and page exclusions: https://support.google.com/adsense/answer/9262311

## Project structure

- **site/** — deployable static website, all pages, assets and scripts. A domain and publisher ID are optional for local testing.
- **config.json** — brand, domain, public support address, AdSense ID, and actual catalog.
- **content/guide-content.json** — source of four original articles.
- **build.py** — regenerates the website with Python standard library only.
- **ads.txt.example** — illustrative file outside the site; do not deploy with a dummy ID.
- **verify.py** — basic static link/markup checks (standard library).

## Important limitations

The site is not hosted, a domain is not registered, and no AdSense account has been submitted or approved. The current checkout link for the eBook was opened and reached the correct $9.99 Gumroad checkout; no purchase was made. All other purchase links must be verified and configured before you sell those products.
