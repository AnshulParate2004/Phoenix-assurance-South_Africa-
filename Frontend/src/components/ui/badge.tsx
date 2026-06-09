import type { ReactNode } from "react";
import { cn } from "@/lib/utils";

const variants: Record<string, string> = {
  low: "bg-emerald-100 text-emerald-800 border-emerald-600",
  medium: "bg-amber-100 text-amber-900 border-amber-600",
  high: "bg-red-100 text-red-800 border-red-600",
  issued: "bg-emerald-100 text-emerald-800 border-emerald-600",
  pending_review: "bg-amber-100 text-amber-900 border-amber-600",
  pending_investigation: "bg-red-100 text-red-800 border-red-600",
  declined: "bg-muted text-muted-foreground border-black",
  default: "bg-secondary text-secondary-foreground border-black",
};

export function Badge({
  children,
  variant = "default",
  className,
}: {
  children: ReactNode;
  variant?: string;
  className?: string;
}) {
  return (
    <span
      className={cn(
        "inline-flex items-center px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider rounded-md border-2",
        variants[variant] ?? variants.default,
        className
      )}
    >
      {children}
    </span>
  );
}
