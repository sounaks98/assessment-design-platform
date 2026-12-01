import { FeaturePage } from "@/components/shared/FeaturePage";

export default function Page() {
  return (
    <FeaturePage
      title="Quality Checks"
      description="Pre-release validation."
      href="/quality"
      intended="Run automated checks for marks, duplicates, and missing assets."
    />
  );
}
