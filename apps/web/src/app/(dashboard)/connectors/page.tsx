import { FeaturePage } from "@/components/shared/FeaturePage";

export default function Page() {
  return (
    <FeaturePage
      title="Connectors"
      description="External data integrations."
      href="/connectors"
      intended="Register SQL, warehouse, vector, and API connectors."
    />
  );
}
