import { proxyResponse, serviceFetch } from "@/lib/services";

export async function GET() {
  return proxyResponse(await serviceFetch("case", "/cases"));
}

export async function POST(request: Request) {
  return proxyResponse(
    await serviceFetch("case", "/cases", {
      method: "POST",
      body: await request.text(),
    }),
  );
}
