import express from "express";
const app = express();

app.get("/hello", (req, res) => {
  res.json({ message: "Hello from Express API!" });
});

const port = process.env.PORT || 3000;
app.listen(port, () => console.log(`Express API running on ${port}`));
