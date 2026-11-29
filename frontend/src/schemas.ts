import { z } from "zod";
export const RiskRespSchema = z.object({ control_id: z.string(), sanitized_note: z.string(), rating: z.enum(["EFFECTIVE", "NEEDS_REMEDIATION", "CRITICAL_DEFICIENCY"]), latency_ms: z.number() });
