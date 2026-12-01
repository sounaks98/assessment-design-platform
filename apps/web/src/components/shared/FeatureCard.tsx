import Link from "next/link";

import { StatusBadge } from "@/components/shared/StatusBadge";
import type { NavItem } from "@/lib/navigation";

type FeatureCardProps = {
  item: NavItem;
};

export function FeatureCard({ item }: FeatureCardProps) {
  const Icon = item.icon;
  return (
    <Link
      href={item.href}
      className="block rounded-lg border bg-card p-4 shadow-sm transition hover:border-primary/40"
    >
      <div className="mb-3 flex items-center justify-between">
        <Icon className="h-5 w-5 text-primary" aria-hidden />
        <StatusBadge label="Placeholder" tone="neutral" />
      </div>
      <h3 className="font-medium">{item.title}</h3>
      <p className="mt-1 text-sm text-muted-foreground">{item.description}</p>
    </Link>
  );
}