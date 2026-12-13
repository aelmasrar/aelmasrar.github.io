import { modules } from "../../src/lib/catalog";
import { test,expect } from "@playwright/test";
test("accueil, catalogue, recherche, cours et ressources",async({page,request},testInfo)=>{
 const errors:string[]=[];page.on("pageerror",e=>errors.push(e.message));
 await page.goto("./");await expect(page.getByRole("heading",{level:1})).toContainText("Comprendre.");
 await page.screenshot({path:`tmp/visual/home-${testInfo.project.name}.png`,fullPage:true});
 await page.getByRole("link",{name:"Explorer les modules"}).click();
 await expect(page.getByRole("heading",{level:1,name:"Le catalogue scientifique."})).toBeVisible();
 await expect.poll(async()=>(await page.getByRole("heading",{level:1}).boundingBox())?.y??0).toBeGreaterThanOrEqual(70);
 await page.getByRole("textbox",{name:"Rechercher dans les modules"}).fill("Regularized Regression");
 await expect(page.getByRole("status")).toContainText("1 module");
 await page.getByRole("link",{name:/Modèles linéaires et régression régularisée/}).last().click();
 await expect(page.locator(".katex").first()).toBeVisible();
 await page.getByRole("link",{name:"Exercices 05"}).click();
 await expect(page.getByRole("heading",{name:/Exercice 5/})).toBeVisible();
 await page.getByRole("link",{name:"Corrections 05"}).click();
 await expect(page.getByRole("heading",{name:/Correction 5/})).toBeVisible();
 const pdf=await request.get(new URL("pdfs/linear-models.pdf",process.env.PLAYWRIGHT_BASE_URL ?? "http://127.0.0.1:4173/data-science-lab/").toString());expect(pdf.ok()).toBeTruthy();expect((await pdf.body()).subarray(0,5).toString()).toBe("%PDF-");
 expect(errors).toEqual([]);
});
test("filtre depuis accueil, thème et notebook exécuté",async({page},testInfo)=>{
 await page.goto("./?ignored=1");
 await page.getByRole("link",{name:/03.*Deep Learning.*\d+ module/}).click();
 await expect(page.getByRole("status")).toContainText(`${modules.filter(m=>m.domain==="deep-learning").length} module`);
 await page.getByRole("button",{name:"Changer le thème clair ou sombre"}).click();
 await page.screenshot({path:`tmp/visual/catalog-theme-${testInfo.project.name}.png`,fullPage:true});
 const theme=await page.locator("html").getAttribute("data-theme");await page.reload();await expect(page.locator("html")).toHaveAttribute("data-theme",theme!);
 await page.goto("./notebooks/backpropagation/");await expect(page.getByRole("heading",{name:"Résultats de l’exécution"})).toBeVisible();
 await expect(page.frameLocator("iframe").getByRole("heading",{name:"Rétropropagation en NumPy : dérivées, stabilité et entraînement"})).toBeVisible();
 const horizontal=await page.evaluate(()=>document.documentElement.scrollWidth>window.innerWidth);expect(horizontal).toBeFalsy();
});
test("navigation latérale et copie de code",async({page,isMobile,context})=>{
 await page.goto("./modules/backpropagation/");
 if(isMobile){await page.getByRole("button",{name:"Ouvrir ou fermer la navigation"}).click();await expect(page.locator("#sidebar")).toBeVisible();await page.locator("#sidebar").getByRole("link",{name:/Vue d’ensemble/}).click();await expect(page.getByRole("heading",{level:1})).toContainText("Comprendre.");await page.goto("./modules/backpropagation/");}
 await context.grantPermissions(["clipboard-read","clipboard-write"]);
 await page.getByRole("button",{name:"Copier le code"}).click();await expect(page.getByText("Copié",{exact:true})).toBeVisible();expect(await page.evaluate(()=>navigator.clipboard.readText())).toContain("softmax_loss");
 await expect(page.locator(".toc").getByRole("navigation",{name:"Table des matières"})).toBeVisible();
 const box=await page.locator(".course-header").boundingBox();expect(box!.width).toBeGreaterThan(250);
});
for(const courseModule of modules){
 test(`ressources complètes : ${courseModule.slug}`,async({page,request})=>{
  await page.goto(`./modules/${courseModule.slug}/`);
  await expect(page.getByRole("heading",{level:1,name:courseModule.title})).toBeVisible();
  await expect(page.locator(".scientific-prose .katex").first()).toBeVisible();
  const pdf=page.getByRole("link",{name:"Consulter le PDF"});
  expect((await request.get((await pdf.getAttribute("href"))!)).ok()).toBeTruthy();
  await page.getByRole("link",{name:"Exercices 05"}).click();
  await expect(page.getByRole("heading",{level:2})).toHaveCount(5);
  await page.getByRole("link",{name:"Corrections 05"}).click();
  await expect(page.getByRole("heading",{level:2})).toHaveCount(5);
  await page.goto(`./notebooks/${courseModule.slug}/`);
  await expect(page.frameLocator("iframe").locator("h1")).toHaveCount(1);
  await expect(page.frameLocator("iframe").locator("img").first()).toBeVisible();
 });
}
