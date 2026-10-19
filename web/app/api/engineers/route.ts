import { proxyResponse, serviceFetch } from "@/lib/services";

export async function GET() {
  return proxyResponse(await serviceFetch("case", "/engineers"));
}