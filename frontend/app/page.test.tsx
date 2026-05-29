import React from "react";
import { render, screen } from "@testing-library/react";

import { Providers } from "@/components/providers";
import HomePage from "./page";

describe("HomePage", () => {
  it("renders the marketing headline", () => {
    render(
      <Providers>
        <HomePage />
      </Providers>,
    );
    expect(screen.getByText(/Extract trusted insights/i)).toBeInTheDocument();
  });
});
