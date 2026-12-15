import Link from "next/link";

/** The main "talk to us" button. Everyone goes to the strategy-call form, so we
 *  can see the website and past results before replying. */
export default function PrimaryCta({
  className,
  children,
  onClick,
}: {
  className?: string;
  children: React.ReactNode;
  onClick?: () => void;
}) {
  return (
    <Link href="/strategy-call" onClick={onClick} className={className}>
      {children}
    </Link>
  );
}
