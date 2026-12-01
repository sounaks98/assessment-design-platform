import { PageHeader } from "@/components/layout/PageHeader";
import { PlaceholderState } from "@/components/shared/PlaceholderState";

type FeaturePageProps = {
  title: string;
  description: string;
  href: string;
  intended: string;
};

export function FeaturePage({ title, description, href, intended }: FeaturePageProps) {
  return (
    <div>
      <PageHeader
        title={title}
        description={description}
        breadcrumbs={[
          { label: "Home", href: "/" },
          { label: title, href },
        ]}
      />
      <div className="space-y-4 p-6">
        <p className="max-w-3xl text-sm text-muted-foreground">{intended}</p>
        <PlaceholderState
          title={`${title} — coming soon`}
          description="This page is part of the initial architecture scaffold. Business logic, data APIs, and workflows will be implemented incrementally."
        />
      </div>
    </div>
  );
}