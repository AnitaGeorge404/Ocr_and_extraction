import { InputHTMLAttributes } from "react";

import { cn } from "@/lib/utils";

export function Input({ className, ...props }: InputHTMLAttributes<HTMLInputElement>) {
  return (
    <input
      className={cn(
        "h-11 w-full rounded-full border border-border bg-card px-4 text-sm outline-none ring-0 placeholder:text-slate-500 focus:border-primary",
        className,
      )}
      {...props}
    />
  );
}

