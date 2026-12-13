import { modules } from "@/lib/catalog";
import React from "react";
import { afterEach,describe,it,expect } from "vitest";
import { render,screen,cleanup } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { CatalogBrowser } from "@/components/catalog-browser";
import { CodeBlock } from "@/components/code-block";
afterEach(cleanup);
describe("Interactions essentielles",()=>{
 it("filtre les modules et permet de réinitialiser une recherche vide",async()=>{const user=userEvent.setup();render(<CatalogBrowser/>);const input=screen.getByRole("textbox",{name:"Rechercher dans les modules"});await user.type(input,"zzzz");expect(screen.getByText("Aucun module ne correspond.")).toBeTruthy();await user.click(screen.getByRole("button",{name:"Réinitialiser la recherche"}));expect(screen.getByRole("status").textContent).toBe(`${modules.length} modules`);await user.click(screen.getByRole("button",{name:/Deep Learning/}));expect(screen.getByRole("status").textContent).toBe(`${modules.filter(m=>m.domain==="deep-learning").length} module${modules.filter(m=>m.domain==="deep-learning").length>1?"s":""}`);expect(screen.getByRole("link",{name:/Réseaux de neurones/})).toBeTruthy();});
 it("copie le texte du code",async()=>{const user=userEvent.setup();render(<CodeBlock><code>print(42)</code></CodeBlock>);await user.click(screen.getByRole("button",{name:"Copier le code"}));expect(await navigator.clipboard.readText()).toBe("print(42)");expect(screen.getByText("Copié")).toBeTruthy();});
});
