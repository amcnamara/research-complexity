import CslibFrontier.Foundations.Combinatorics.Expander.Zigzag
import CslibFrontier.Foundations.Combinatorics.Expander.Tensor
import CslibFrontier.Computability.Circuit.Monotone.MatchingExponential.Graph.BlowUp
import CslibFrontier.Computability.Circuit.Monotone.MatchingExponential.Graph.Expander

/-! A common alphabet and hardness threshold for the differently masked products.
The Tanner step follows the argument for the single torus in CF Graph/Expander.lean. -/

open Cslib Cslib.RotationMap Cslib.CryptoNotes.MonotoneMatching Finset

namespace Masked

variable {X A E : Type}

lemma power_perms (G : RotationMap X A) (h : ∀ i, Function.Bijective (fun x => G.neighbor x i))
    (k : ℕ) (w : Fin k → A) :
    Function.Bijective (fun x => (G.pow k).neighbor x w) := by
  induction k with
  | zero => exact Function.bijective_id
  | succ k ih =>
    simp only [neighbor_pow_succ]
    exact (ih (Fin.tail w)).comp (h (w 0))

noncomputable def paths (G : RotationMap X A)
    (h : ∀ i, Function.Bijective (fun x => G.neighbor x i))
    (k : ℕ) (w : Fin k → A) : Equiv.Perm X :=
  Equiv.ofBijective _ (power_perms G h k w)

lemma zig_perms (G : RotationMap X A) (H : RotationMap A E)
    (hp : ∀ j, Function.Bijective (fun a => H.neighbor a j)) (ij : E × E) :
    Function.Bijective (fun x => (G.zigzag H).neighbor x ij) := by
  have pair (j : E) := (Function.bijective_id (α := X)).prodMap (hp j)
  exact (pair ij.2).comp (G.rot_involutive.bijective.comp (pair ij.1))

private lemma tanner_arith {n s b u : ℝ} (hn : 0 < n) (_hs : 0 ≤ s) (hb : 0 ≤ b)
    (hu : 0 ≤ u) (hu' : u ≤ 1 / 2) (small : 9 * s ≤ n)
    (h : s * n ≤ b * (s + u ^ 2 * (n - s))) : 3 * s ≤ b := by
  have hsq : u ^ 2 ≤ 1 / 4 := by nlinarith
  have hcoef : s + u ^ 2 * (n - s) ≤ n / 3 := by
    linarith [mul_le_mul_of_nonneg_right hsq (show 0 ≤ n - s by linarith)]
  apply le_of_mul_le_mul_right _ hn
  linarith [mul_le_mul_of_nonneg_left hcoef hb]

variable [Fintype X] [Fintype A] [Nonempty X] [Nonempty A] [DecidableEq X]

lemma expansion (G : RotationMap X A) (hp : ∀ i, Function.Bijective (fun x => G.neighbor x i))
    (k : ℕ) (hgap : (G.pow k).spectralExpansion ≤ 1 / 2) :
    Expands (paths G hp k) := by
  let W := G.pow k
  have bound (S : Finset X) (hs : #S ≤ Fintype.card X / 9) :
      3 * (#S : ℝ) ≤ #((S.biUnion fun v => univ.image (W.neighbor v))) := by
    have hs' : 9 * #S ≤ Fintype.card X := by omega
    exact tanner_arith (Nat.cast_pos.mpr Fintype.card_pos) (Nat.cast_nonneg _)
      (Nat.cast_nonneg _) W.spectralExpansion_nonneg hgap (by exact_mod_cast hs')
      (W.card_mul_card_le_card_neighbors_mul S)
  have forward (x y : X) : (∃ w, paths G hp k w x = y) ↔ ∃ w, W.neighbor x w = y := Iff.rfl
  have backward (x y : X) : (∃ w, paths G hp k w y = x) ↔ ∃ w, W.neighbor x w = y := by
    rw [forward]
    constructor <;> rintro ⟨w, rfl⟩ <;> exact ⟨_, W.neighbor_neighbor_rot _ w⟩
  constructor
  · intro S hs
    have eq : Cslib.Bipartite.neighbors (fun x y => ∃ w, paths G hp k w x = y) S =
        S.biUnion (fun v => univ.image (W.neighbor v)) := by
      ext
      simp only [Cslib.Bipartite.mem_neighbors, forward, mem_biUnion, mem_image, mem_univ,
        true_and]
    rw [eq]
    exact bound S hs
  · intro S hs
    have eq : Cslib.Bipartite.neighbors (fun x y => ∃ w, paths G hp k w y = x) S =
        S.biUnion (fun v => univ.image (W.neighbor v)) := by
      ext x
      simp only [Cslib.Bipartite.mem_neighbors, mem_biUnion, mem_image, mem_univ, true_and]
      exact exists_congr fun v => and_congr_right fun _ => backward v x
    rw [eq]
    exact bound S hs

/-- One gap and one walk length suffice for all outer data sets, portal counts
and masks. Only the alphabet E of the small graph is fixed. -/
theorem uniform_hard (E : Type) [Fintype E] [Nonempty E] (δ : ℝ) (hδ : 0 ≤ δ)
    (k : ℕ) (hk : (1 - δ / 576) ^ k ≤ 1 / 2) :
    ∃ t > 0, ∃ m₀ : ℕ, ∀ (V D : Type) [Fintype V] [Fintype D] [Nonempty V] [Nonempty D]
      [DecidableEq V] [DecidableEq D] (G : RotationMap V D) (H : RotationMap D E)
      (hp : ∀ j, Function.Bijective (fun a => H.neighbor a j)),
      G.spectralExpansion ≤ 1 - δ → H.spectralExpansion ≤ 23 / 24 →
      m₀ ≤ Fintype.card (V × D) →
      HardToSeparate (blowUp (paths (G.zigzag H) (zig_perms G H hp) k) (Fin t))
        (2 ^ (2 * Fintype.card (V × D))) := by
  obtain ⟨t, ht, m, hard⟩ := blowUp_hard (Fin k → E × E)
  refine ⟨t, ht, m, ?_⟩
  intro V D _ _ _ _ _ _ G H hp hg hh hm
  apply hard _ _ _ hm
  apply expansion
  have diff : (1 / 24 : ℝ) ^ 2 ≤ (1 - H.spectralExpansion) ^ 2 := by
    gcongr
    linarith
  have hμ : (G.zigzag H).spectralExpansion ≤ 1 - δ / 576 := by
    apply (G.spectralExpansion_zigzag_le_one_sub H).trans
    have step := mul_le_mul (show δ ≤ 1 - G.spectralExpansion by linarith) diff
      (sq_nonneg _) (show 0 ≤ 1 - G.spectralExpansion by linarith)
    linarith
  exact ((G.zigzag H).spectralExpansion_pow_le k).trans
    ((pow_le_pow_left₀ (G.zigzag H).spectralExpansion_nonneg hμ k).trans hk)

#print axioms expansion
#print axioms uniform_hard
end Masked
