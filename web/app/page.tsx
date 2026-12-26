"use client";

import { useState, type SyntheticEvent } from "react";
import styles from "./page.module.css";

const Home = () => {
  const [data, setData] = useState("");
  const [description, setDescription] = useState("");
  const [image, setImage] = useState("/qr-exemple.png");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (event: SyntheticEvent) => {
    event.preventDefault();
    setLoading(true);
    setError("");

    try {
      const response = await fetch("/api/qr/style", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ data, description }),
      });
      if (!response.ok) throw new Error();

      // La réponse est une image : on crée une adresse temporaire
      setImage(URL.createObjectURL(await response.blob()));
    } catch {
      setError("Impossible de générer le QR code.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className={styles.page}>
      <h1>QR Studio AI</h1>

      <form className={styles.form} onSubmit={handleSubmit}>
        <input
          value={data}
          onChange={(e) => setData(e.target.value)}
          placeholder="Ton lien"
          maxLength={300}
          required
        />
        <input
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          placeholder="Ton style, ex : néon rose etc.."
          maxLength={300}
          required
        />
        <button disabled={loading}>
          {loading ? "Création..." : "Générer"}
        </button>
      </form>

      {error && <p>{error}</p>}
      {image && <img src={image} alt="QR code généré" width={300} />}
    </main>
  );
};

export default Home;