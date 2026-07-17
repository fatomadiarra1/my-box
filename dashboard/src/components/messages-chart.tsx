"use client";

import {
  Area,
  AreaChart,
  CartesianGrid,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from "recharts";

const data = [
  { week: "S1", messages: 42, ideas: 12 },
  { week: "S2", messages: 58, ideas: 18 },
  { week: "S3", messages: 51, ideas: 15 },
  { week: "S4", messages: 73, ideas: 24 },
  { week: "S5", messages: 66, ideas: 21 },
  { week: "S6", messages: 88, ideas: 30 },
];

/** Weekly messages/ideas trend (sample data until the API feeds it). */
export function MessagesChart() {
  return (
    <ResponsiveContainer width="100%" height={280}>
      <AreaChart data={data} margin={{ top: 10, right: 10, left: -20, bottom: 0 }}>
        <defs>
          <linearGradient id="m" x1="0" y1="0" x2="0" y2="1">
            <stop offset="5%" stopColor="hsl(221 83% 53%)" stopOpacity={0.5} />
            <stop offset="95%" stopColor="hsl(221 83% 53%)" stopOpacity={0} />
          </linearGradient>
          <linearGradient id="i" x1="0" y1="0" x2="0" y2="1">
            <stop offset="5%" stopColor="hsl(160 84% 39%)" stopOpacity={0.5} />
            <stop offset="95%" stopColor="hsl(160 84% 39%)" stopOpacity={0} />
          </linearGradient>
        </defs>
        <CartesianGrid strokeDasharray="3 3" stroke="hsl(217 33% 25%)" vertical={false} />
        <XAxis dataKey="week" stroke="hsl(215 20% 65%)" fontSize={12} />
        <YAxis stroke="hsl(215 20% 65%)" fontSize={12} />
        <Tooltip
          contentStyle={{
            background: "hsl(222 47% 11%)",
            border: "1px solid hsl(217 33% 20%)",
            borderRadius: 12,
          }}
        />
        <Area type="monotone" dataKey="messages" stroke="hsl(221 83% 53%)" fill="url(#m)" />
        <Area type="monotone" dataKey="ideas" stroke="hsl(160 84% 39%)" fill="url(#i)" />
      </AreaChart>
    </ResponsiveContainer>
  );
}
