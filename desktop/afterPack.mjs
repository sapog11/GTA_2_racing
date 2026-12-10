// Embeds icon + version info into the Windows exe without wine (pure JS).
import fs from 'fs';import path from 'path';import * as R from 'resedit';
export default async function (ctx) {
  if (ctx.electronPlatformName !== 'win32') return;
  const exe = path.join(ctx.appOutDir, ctx.packager.appInfo.productFilename + '.exe');
  const e = R.NtExecutable.from(fs.readFileSync(exe), { ignoreCert: true }), res = R.NtExecutableResource.from(e);
  const ico = R.Data.IconFile.from(fs.readFileSync(new URL('./icon.ico', import.meta.url)));
  R.Resource.IconGroupEntry.replaceIconsForResource(res.entries, 1, 1033, ico.icons.map(i => i.data));
  const vi = R.Resource.VersionInfo.fromEntries(res.entries)[0] || R.Resource.VersionInfo.createEmpty();
  const v = ctx.packager.appInfo.version.split('.').map(Number);
  vi.setFileVersion(...v, 0); vi.setProductVersion(...v, 0);
  vi.setStringValues({ lang: 1033, codepage: 1200 }, { ProductName: 'ÚSTÍ – Město andělů', FileDescription: 'ÚSTÍ – Město andělů', CompanyName: 'ZORYX Team s.r.o.', LegalCopyright: '© ZORYX Team s.r.o.', OriginalFilename: 'USTI-Mesto-andelu.exe' });
  vi.outputToResourceEntries(res.entries); res.outputResource(e); fs.writeFileSync(exe, Buffer.from(e.generate()));
}
