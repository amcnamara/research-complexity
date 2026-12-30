import Certificates
import Mathlib.Data.Real.Basic

/- Real dual slacks to the finite price. 'identity' below is a numerical
   hypothesis. The existence of matching dual prices uses Edmonds and LP
   duality in the accompanying proof. -/

open Finset
namespace TransferCheck

private theorem somePos {α : Type} {s : Finset α} {f : α → ℝ}
    (nn : ∀ i, 0 ≤ f i) : 0 < ∑ i ∈ s, f i ↔ ∃ i ∈ s, 0 < f i := by
  constructor
  · intro h
    by_contra no
    have eq : ∑ i ∈ s, f i = 0 := sum_eq_zero (fun i hi =>
      le_antisymm (le_of_not_gt (fun p => no ⟨i,hi,p⟩)) (nn i))
    exact h.ne' eq
  · exact sum_pos' (fun i _ => nn i)

private theorem eitherPos {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 < a + b ↔ 0 < a ∨ 0 < b := by
  constructor
  · intro z
    rcases ha.eq_or_lt with e | h
    · right
      rwa [← e, zero_add] at z
    · exact Or.inl h
  · exact fun h => h.elim (fun p => add_pos_of_pos_of_nonneg p hb)
      (fun p => add_pos_of_nonneg_of_pos ha p)

def bitLoss (g : Bool → Bool → ℝ) (t : Triple) :=
  let v := g t.1 t.2.1
  max 0 v - if t.2.2 then v else 0

theorem localNonneg (g : Bool → Bool → ℝ) (t : Triple) : 0 ≤ bitLoss g t := by
  apply sub_nonneg.mpr
  split
  · exact le_max_right _ _
  · exact le_max_left _ _

-- Prices with value zero can be used for missing constraints and edges.
-- A cut is represented by its crossing labels. Equal cut rows can be merged.
structure Prices (n e h : ℕ) where
  used : Word n → Word e
  pattern : Word n → Fin h → Triple
  residual : Word n → ℝ
  edge : Word n → Fin e → ℝ
  cut : Word n → Word e → ℝ
  gain : Word n → Fin h → Bool → Bool → ℝ
  hr : ∀ a, 0 ≤ residual a
  he : ∀ a i, 0 ≤ edge a i
  hc : ∀ a c, 0 ≤ cut a c

variable {n e h : ℕ} (p : Prices n e h)

def Prices.data : Data n e h where
  used := p.used
  pattern := p.pattern
  strict a := 0 < p.residual a
  absent a i := 0 < p.edge a i
  tight a c := 0 < p.cut a c
  loss a i t := 0 < bitLoss (p.gain a i) t

def Prices.cross (a b : Word n) (c : Word e) : ℝ :=
  p.cut a c * ↑((c ∩ p.used b).card - 1)

def Prices.slack (a b : Word n) : ℝ :=
  p.residual a + ((∑ i ∈ p.used b, p.edge a i) +
    ((∑ c, p.cross a b c) + ∑ i, bitLoss (p.gain a i) (p.pattern b i)))

theorem crossing (a b : Word n) (c : Word e) :
    0 < p.cross a b c ↔ 0 < p.cut a c ∧ 2 ≤ (c ∩ p.used b).card := by
  rw [Prices.cross, mul_pos_iff, Nat.cast_pos]
  have no := not_lt.mpr (p.hc a c)
  have eq : 0 < (c ∩ p.used b).card - 1 ↔ 2 ≤ (c ∩ p.used b).card := by omega
  simp only [no, false_and, or_false, eq]

theorem support (a b : Word n) : 0 < p.slack a b ↔ positive p.data a b := by
  let l := fun i => bitLoss (p.gain a i) (p.pattern b i)
  have hn : ∀ i, 0 ≤ l i := fun i => localNonneg _ _
  have cn : ∀ c, 0 ≤ p.cross a b c := fun c => mul_nonneg (p.hc _ _) (Nat.cast_nonneg _)
  have ls : 0 ≤ ∑ i, l i := sum_nonneg (fun i _ => hn i)
  have cs : 0 ≤ ∑ c, p.cross a b c := sum_nonneg (fun c _ => cn c)
  have es : 0 ≤ ∑ i ∈ p.used b, p.edge a i := sum_nonneg (fun i _ => p.he a i)
  change 0 < p.residual a + ((∑ i ∈ p.used b, p.edge a i) +
    ((∑ c, p.cross a b c) + ∑ i, l i)) ↔ _
  rw [eitherPos (p.hr a) (add_nonneg es (add_nonneg cs ls)),
      eitherPos es (add_nonneg cs ls), eitherPos cs ls,
      somePos (p.he a), somePos cn, somePos hn]
  simp only [mem_univ, true_and, crossing, positive, Prices.data, l]

theorem fromPrices {r E m : ℕ} (bucket : Word r → Finset (Word n))
    (full : ∀ b, ∃ j, b ∈ bucket j) (price : Word r → Prices n e h)
    (identity : ∀ j a b, b ∈ bucket j →
      (((a ∩ b).card : ℝ) - 1)^2 = (price j).slack a b)
    (he : e ≤ E) (hh : h ≤ m) :
    2^n ≤ 2^r * volume n (budget E m) := by
  refine bound bucket full (fun j => (price j).data) ?_ he hh
  intro j a b hb
  rw [← support, ← identity j a b hb, sq_pos_iff, sub_ne_zero]
  exact not_congr Nat.cast_eq_one.symm

#print axioms localNonneg
#print axioms crossing
#print axioms support
#print axioms fromPrices
end TransferCheck
