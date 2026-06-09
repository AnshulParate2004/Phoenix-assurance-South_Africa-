import { Link } from "react-router-dom";
import { Shield, ArrowRight, Zap } from "lucide-react";
import { Button } from "@/components/ui/button";
import { motion } from "framer-motion";

export default function Landing() {
  return (
    <div className="min-h-screen bg-background">
      <header className="border-b-2 border-black bg-card px-6 h-14 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="h-8 w-8 bg-primary rounded-lg border-2 border-black flex items-center justify-center">
            <Shield className="h-4 w-4 text-primary-foreground" />
          </div>
          <span className="font-bold font-display">Phoenix Assurance</span>
        </div>
        <Link to="/app">
          <Button size="sm">Open console</Button>
        </Link>
      </header>

      <section className="max-w-4xl mx-auto px-6 py-20 text-center">
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}>
          <p className="text-xs font-bold uppercase tracking-widest text-primary mb-4">
            Motor underwriting · South Africa
          </p>
          <h1 className="text-4xl md:text-5xl font-bold font-display tracking-tight mb-6">
            AI risk assessment in under 2 minutes
          </h1>
          <p className="text-muted-foreground text-lg max-w-2xl mx-auto mb-10">
            Secure. Compliant. Transparent. Score risk, detect fraud, recommend premium, and route
            straight-through or to your underwriters — aligned with your Phoenix architecture.
          </p>
          <div className="flex flex-wrap gap-4 justify-center">
            <Link to="/app">
              <Button size="lg">
                Launch workbench
                <ArrowRight className="h-4 w-4" />
              </Button>
            </Link>
            <Link to="/app/applications/new">
              <Button size="lg" variant="outline">
                <Zap className="h-4 w-4" />
                New motor quote
              </Button>
            </Link>
          </div>
        </motion.div>

        <div className="grid md:grid-cols-3 gap-4 mt-16 text-left">
          {[
            { title: "Risk scoring", desc: "0–100 score with explainable drivers" },
            { title: "Fraud signals", desc: "Rule-based screening, FRISS-ready" },
            { title: "STP routing", desc: "Auto-bind low risk; queue the rest" },
          ].map((f) => (
            <div
              key={f.title}
              className="p-5 rounded-xl border-2 border-black bg-card shadow-[4px_4px_0px_0px_rgba(0,0,0,1)]"
            >
              <h3 className="font-semibold mb-1">{f.title}</h3>
              <p className="text-sm text-muted-foreground">{f.desc}</p>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
