import { proxyResponse, serviceFetch } from "@/lib/services";

type Context = { params: Promise<{ id: string }> };

export async function GET(_request: Request, { params }: Context) {
  const { id } = await params;
  return proxyResponse(await serviceFetch("case", `/cases/${id}`));
}

export async function PATCH(request: Request, { params }: Context) {
  const { id } = await params;
  return proxyResponse(await serviceFetch("case", `/cases/${id}`, {
    method: "PATCH",
    body: await request.text(),
  }));
}
