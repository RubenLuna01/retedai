import { authorizationHeaders, proxyResponse, serviceFetch } from "@/lib/services";

export async function DELETE(request: Request) {
  return proxyResponse(
    await serviceFetch("auth", "/auth/session", {
      method: "DELETE",
      headers: authorizationHeaders(request),
    }),
  );
}
