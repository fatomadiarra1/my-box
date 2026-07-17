import Link from "next/link";
import { ArrowRight, ShieldCheck, Sparkles } from "lucide-react";

import { buttonVariants } from "@/components/ui/button";
import { cn } from "@/lib/utils";

/** Marketing / entry landing page. */
export default function Home() {
  return (
    <main className="relative min-h-screen overflow-hidden">
      <div className="pointer-events-none absolute inset-0 bg-[radial-gradient(60%_50%_at_50%_0%,hsl(221_83%_53%/0.15),transparent)]" />
      <div className="mx-auto flex max-w-4xl flex-col items-center px-6 py-32 text-center">
        <span className="mb-6 inline-flex items-center gap-2 rounded-full border border-border bg-card/50 px-4 py-1.5 text-sm text-muted-foreground backdrop-blur">
          <Sparkles className="h-4 w-4 text-primary" /> Écoute intelligente des salariés
        </span>
        <h1 className="bg-gradient-to-b from-foreground to-foreground/60 bg-clip-text text-5xl font-bold tracking-tight text-transparent sm:text-6xl">
          My Box
        </h1>
        <p className="mt-6 max-w-xl text-lg text-muted-foreground">
          Communiquez avec votre entreprise de manière simple, confidentielle et sécurisée.
          Améliorez le climat social grâce à l&apos;IA.
        </p>
        <div className="mt-10 flex items-center gap-4">
          <Link href="/login" className={cn(buttonVariants({ size: "lg" }))}>
            Accéder au dashboard <ArrowRight className="h-4 w-4" />
          </Link>
          <span className="inline-flex items-center gap-2 text-sm text-muted-foreground">
            <ShieldCheck className="h-4 w-4 text-emerald-500" /> RGPD & chiffrement AES
          </span>
        </div>
      </div>
    </main>
  );
}
