import { PageHeader } from "@/components/layout/PageHeader";
import { FeatureCard } from "@/components/shared/FeatureCard";
import { StatusBadge } from "@/components/shared/StatusBadge";
import { mainNavItems } from "@/lib/navigation";

const demoStats = [
  { label: "Modules scaffolded", value: "14", note: "Demonstration only" },
  { label: "Target boards (future)", value: "Multi-board", note: "CBSE is initial focus" },
  { label: "API status", value: "Placeholder", note: "Connect /api/v1 when backend runs" },
];

export default function DashboardPage() {
  const modules = mainNavItems.filter((item) => item.href !== "/");

  return (
    <div>
      <PageHeader
        title="Dashboard"
        description="Static demonstration overview for the Assessment Design Platform scaffold. Numbers below are not operational metrics."
      />
      <div className="space-y-8 p-6">
        <section aria-labelledby="demo-stats-heading">
          <h2
            id="demo-stats-heading"
            className="mb-3 text-sm font-semibold uppercase tracking-wide text-muted-foreground"
          >
            Demonstration summary
          </h2>
          <div className="grid gap-4 md:grid-cols-3">
            {demoStats.map((stat) => (
              <div key={stat.label} className="rounded-lg border bg-card p-4">
                <div className="flex items-center justify-between">
                  <p className="text-sm text-muted-foreground">{stat.label}</p>
                  <StatusBadge label="Demo" tone="warning" />
                </div>
                <p className="mt-2 text-2xl font-semibold">{stat.value}</p>
                <p className="mt-1 text-xs text-muted-foreground">{stat.note}</p>
              </div>
            ))}
          </div>
        </section>
        <section aria-labelledby="modules-heading">
          <h2
            id="modules-heading"
            className="mb-3 text-sm font-semibold uppercase tracking-wide text-muted-foreground"
          >
            Platform modules
          </h2>
          <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
            {modules.map((item) => (
              <FeatureCard key={item.href} item={item} />
            ))}
          </div>
        </section>
      </div>
    </div>
  );
}