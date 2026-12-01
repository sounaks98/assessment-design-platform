import type { LucideIcon } from "lucide-react";
import {
  BarChart3,
  BookOpen,
  Bot,
  Cable,
  CheckCircle2,
  FileKey,
  FileStack,
  GitBranch,
  LayoutDashboard,
  Library,
  Settings,
  Shapes,
} from "lucide-react";

export type NavItem = {
  title: string;
  href: string;
  icon: LucideIcon;
  description: string;
};

export const mainNavItems: NavItem[] = [
  {
    title: "Dashboard",
    href: "/",
    icon: LayoutDashboard,
    description: "Overview and demonstration metrics.",
  },
  {
    title: "Curriculum",
    href: "/curriculum",
    icon: BookOpen,
    description: "Curriculum tree, units, chapters, and learning outcomes.",
  },
  {
    title: "Board Profiles",
    href: "/board-profiles",
    icon: Shapes,
    description: "Examination patterns and board-specific configuration.",
  },
  {
    title: "Question Bank",
    href: "/question-bank",
    icon: Library,
    description: "Questions, tagging, and approval lifecycle.",
  },
  {
    title: "Blueprint",
    href: "/blueprint",
    icon: FileStack,
    description: "Assessment blueprints and mark allocation.",
  },
  {
    title: "Paper Generation",
    href: "/paper-generation",
    icon: GitBranch,
    description: "Assemble papers under blueprint constraints.",
  },
  {
    title: "Answer Keys",
    href: "/answer-keys",
    icon: FileKey,
    description: "Model answers and marking schemes.",
  },
  {
    title: "Review Workflow",
    href: "/workflow",
    icon: CheckCircle2,
    description: "Review and approval for questions and papers.",
  },
  {
    title: "Quality Checks",
    href: "/quality",
    icon: CheckCircle2,
    description: "Automated validation before release.",
  },
  {
    title: "Analytics",
    href: "/analytics",
    icon: BarChart3,
    description: "Item analysis and learning outcome insights.",
  },
  {
    title: "AI Configuration",
    href: "/ai-settings",
    icon: Bot,
    description: "Logical model profiles and routing policies.",
  },
  {
    title: "Connectors",
    href: "/connectors",
    icon: Cable,
    description: "External data sources and storage integrations.",
  },
  {
    title: "Administration",
    href: "/administration",
    icon: Settings,
    description: "Tenants, users, and platform settings.",
  },
];