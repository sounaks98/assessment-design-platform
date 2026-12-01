import { FeaturePage } from "@/components/shared/FeaturePage";

export default function Page() {
  return (
    <FeaturePage
      title="Administration"
      description="Tenant and user management."
      href="/administration"
      intended="Roles, tenants, policies, and platform configuration."
    />
  );
}
