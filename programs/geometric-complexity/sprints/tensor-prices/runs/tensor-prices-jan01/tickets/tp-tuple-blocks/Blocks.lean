import Mathlib.Data.Real.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

/-! Local steps of the repeated restriction in blocks.md and reuse.md. -/
namespace RepeatedSupports
open Finset Module LinearMap
open scoped Classical
noncomputable section

/-- The active constraint at a later price is exactly the new one on
the subspace on which the earlier payment is zero. -/
theorem later {V : Type*} (past fresh pay : V → ℝ) (ξ : ℝ)
    (h : ∀ x, pay x = (1-ξ) * past x + ξ * fresh x)
    (x : V) (hx : past x = 0) : pay x = ξ * fresh x := by
  rw [h, hx, mul_zero, zero_add]

section Exact
variable {α : Type*} [Fintype α] [DecidableEq α]

/-- A live full-spark block can support no new nonzero coefficient unless
it is exhausted. H consists of changes on this one block. K and I are
the old and the current active coordinates in the block. -/
theorem exhaust (H : Set (α → ℝ)) (r : ℕ)
    (extend : ∀ S : Finset α, S.card ≤ r → ∀ a : α → ℝ, ∃ x ∈ H, ∀ i ∈ S, x i = a i)
    (detect : ∀ S : Finset α, r ≤ S.card → ∀ x ∈ H, (∀ i ∈ S, x i = 0) → x = 0)
    (K I : Finset α) (d : α → ℝ) (supp : ∀ i, i ∉ I → d i = 0)
    (kill : ∀ x ∈ H, (∀ i ∈ K, x i = 0) → ∑ i, d i * x i = 0)
    (j : α) (hj : j ∉ K) (hd : d j ≠ 0)
    (x : α → ℝ) (hx : x ∈ H) (hz : ∀ i ∈ K ∪ I, x i = 0) : x = 0 := by
  rcases le_total r (K ∪ I).card with h | h
  · exact detect _ h x hx hz
  obtain ⟨y, hy, hit⟩ := extend _ h (fun i => if i = j then 1 else 0)
  have zero : ∀ i ∈ K, y i = 0 := by
    intro i hi
    rw [hit i (mem_union.mpr (.inl hi)), if_neg (show i ≠ j from fun e => hj (e ▸ hi))]
  have hsum := kill y hy zero
  have hi : j ∈ I := by
    by_cases hin : j ∈ I
    · exact hin
    · exact False.elim (hd (supp j hin))
  have diag : y j = 1 := by
    rw [hit j (mem_union.mpr (.inr hi)), if_pos rfl]
  rw [sum_eq_single j, diag, mul_one] at hsum
  · exact (hd hsum).elim
  · intro i _ ne
    by_cases b : i ∈ I
    · rw [hit i (mem_union.mpr (.inr b)), if_neg ne, mul_zero]
    · rw [supp i b, zero_mul]
  · exact fun hh => (hh (mem_univ _)).elim
end Exact

/-- Rank lost by the projection to newly active positions when restricted
to the remaining kernel. R and S read disjoint old and new positions. -/
theorem defect {V U W : Type*} [AddCommGroup V] [Module ℝ V]
    [AddCommGroup U] [Module ℝ U] [AddCommGroup W] [Module ℝ W]
    [FiniteDimensional ℝ V] (R : V →ₗ[ℝ] U) (S : V →ₗ[ℝ] W)
    (old fresh Δ : ℕ)
    (rankOld : finrank ℝ (range R) ≤ old)
    (rankBoth : min (old + fresh) (finrank ℝ V) ≤ finrank ℝ (range (R.prod S)) + Δ)
    (live : Δ < finrank ℝ (ker (R.prod S))) :
    fresh ≤ finrank ℝ (range (S.domRestrict (ker R))) + Δ := by
  let T := S.domRestrict (ker R)
  have eq : (ker T).map (ker R).subtype = ker (R.prod S) := by
    ext x
    constructor
    · rintro ⟨z, hz, rfl⟩
      change (R.prod S) z.val = 0
      exact Prod.ext (mem_ker.mp z.property) (mem_ker.mp hz)
    · intro h
      have hh := mem_ker.mp h
      have hR : R x = 0 := congrArg Prod.fst hh
      have hS : S x = 0 := congrArg Prod.snd hh
      exact ⟨⟨x, mem_ker.mpr hR⟩, mem_ker.mpr hS, rfl⟩
  have he := congrArg (fun B : Submodule ℝ V => finrank ℝ B) eq
  dsimp only at he
  rw [Submodule.finrank_map_subtype_eq] at he
  have ha := R.finrank_range_add_finrank_ker
  have hb := (R.prod S).finrank_range_add_finrank_ker
  have hc := T.finrank_range_add_finrank_ker
  change fresh ≤ finrank ℝ (range T) + Δ
  omega

/-- A transition consumes a different block each time, even when
several other blocks could have been chosen instead. -/
theorem stages {ι : Type*} [Fintype ι] (n : ℕ)
    (b : ℕ → ι → ℕ) (Δ : ι → ℕ)
    (mono : ∀ i t u, t ≤ u → b u i ≤ b t i)
    (progress : ∀ t : Fin n, ∃ i, Δ i < b t.val i ∧ b (t.val+1) i ≤ Δ i) :
    n ≤ Fintype.card ι := by
  choose f hf using progress
  have aux {i j : Fin n} (lt : i < j) (eq : f i = f j) : False := by
    have h := mono (f i) (i.val+1) j.val lt
    have u := h.trans (hf i).2
    rw [eq] at u
    exact (Nat.not_le.mpr (hf j).1) u
  have inj : Function.Injective f := by
    intro i j h
    rcases lt_trichotomy i j with lt|e|gt
    · exact (aux lt h).elim
    · exact e
    · exact (aux gt h.symm).elim
  simpa using Fintype.card_le_of_injective f inj

/-- A pair of digit positions separates one index from two others. -/
theorem digits {ι β : Type*} (code : ι → β → Bool) (inj : Function.Injective code)
    (i j k : ι) (hj : i ≠ j) (hk : i ≠ k) :
    ∃ e f, code i e ≠ code j e ∧ code i f ≠ code k f := by
  have one (u : ι) (hu : i ≠ u) : ∃ e, code i e ≠ code u e := by
    by_contra fail
    apply hu
    apply inj
    funext e
    by_contra h
    exact fail ⟨e, h⟩
  obtain ⟨e, he⟩ := one j hj
  obtain ⟨f, hf⟩ := one k hk
  exact ⟨e, f, he, hf⟩


/-- A part's cumulative cost. The potential u + r - z before the crossing
changes to 2e + l + f afterwards. The crossing is omitted, even if it
would carry the entire interaction of the parent. -/
theorem amortize (u f z g : ℕ → ℕ) (r e l last : ℕ)
    (mon : ∀ i, u i ≤ u (i+1))
    (ranks : ∀ i, z i ≤ f i ∧ f i ≤ r ∧ f i ≤ u i ∧
       f i ≤ z i + l ∧ min (u i) r ≤ f i + e)
    (charge : ∀ i, g i + f i ≤ f (i+1) ∧ g i + u i + z (i+1) ≤ u (i+1) + z i) :
    (∑ i ∈ Finset.range last, if u i < r ∧ r ≤ u (i+1) then 0 else g i) ≤ 2*e+l := by
  let pot (i : ℕ) := if u i < r then u i + r - z i else 2*e+l+f i
  let cost (i : ℕ) := if u i < r ∧ r ≤ u (i+1) then 0 else g i
  have bounds (i : ℕ) : r ≤ pot i ∧ pot i ≤ r + 2*e+l := by
    have a := ranks i
    unfold pot
    split <;> omega
  have step (i : ℕ) : pot i + cost i ≤ pot (i+1) := by
    have a := ranks i
    have b := ranks (i+1)
    have c := charge i
    have d := mon i
    unfold cost pot
    split_ifs <;> omega
  have total (n : ℕ) : r + ∑ i ∈ Finset.range n, cost i ≤ pot n := by
    induction n with
    | zero => simpa using (bounds 0).1
    | succ n ih =>
      rw [Finset.sum_range_succ, ← Nat.add_assoc]
      exact (Nat.add_le_add_right ih _).trans (step n)
  change (∑ i ∈ Finset.range last, cost i) ≤ 2*e+l
  have h := (total last).trans (bounds last).2
  omega

/-- For an undivided parent, use f instead of u in the second estimate
and keep every stage. -/
theorem whole (f z g : ℕ → ℕ) (l last : ℕ)
    (bounds : ∀ i, z i ≤ f i ∧ f i ≤ z i + l)
    (charge : ∀ i, g i + f i + z (i+1) ≤ f (i+1) + z i) :
    ∑ i ∈ Finset.range last, g i ≤ l := by
  have total (n : ℕ) : (∑ i ∈ Finset.range n, g i) + z n ≤ f n := by
    induction n with
    | zero => simpa using (bounds 0).1
    | succ n ih =>
      rw [Finset.sum_range_succ]
      have h := charge n
      omega
  have h := (total last).trans (bounds last).2
  omega

/-- Each parent has at most one omitted stage. -/
theorem unique_cross (u : ℕ → ℕ) (mono : ∀ i j, i ≤ j → u i ≤ u j)
    (r i j : ℕ) (first : u i < r ∧ r ≤ u (i+1))
    (second : u j < r ∧ r ≤ u (j+1)) : i = j := by
  rcases lt_trichotomy i j with h|h|h
  · have a := mono (i+1) j h
    omega
  · exact h
  · have a := mono (j+1) i h
    omega

#print axioms amortize
#print axioms whole
#print axioms unique_cross

#print axioms later
#print axioms exhaust
#print axioms defect
#print axioms stages
#print axioms digits
end
end RepeatedSupports
