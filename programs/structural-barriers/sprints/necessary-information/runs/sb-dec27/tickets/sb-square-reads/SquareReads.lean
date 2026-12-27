import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Local counting for an open square with its perimeter protected. -/
namespace SquareReads
open Finset

/-- Give each selected face a mistaken edge, including potential strong mistakes. -/
theorem repairCount {E F : Type} [DecidableEq E] [DecidableEq F]
    (bad : Finset E) (seen : Finset F) (touch : E → Finset F) (redo : F → Finset E)
    (two : ∀ e ∈ bad, (touch e).card ≤ 2)
    (four : ∀ f ∈ seen, (redo f).card ≤ 4)
    (witness : ∀ f ∈ seen, ∃ e ∈ bad, f ∈ touch e) :
    (seen.biUnion redo).card ≤ 8 * bad.card := by
  have inc : seen ⊆ bad.biUnion touch := fun f hf => mem_biUnion.mpr (witness f hf)
  have faces := (card_le_card inc).trans (card_biUnion_le_card_mul bad touch 2 two)
  have copies := card_biUnion_le_card_mul seen redo 4 four
  omega

/-- Cell (i,j) has center (i+1/2,j+1/2). -/
abbrev Cell := ℕ × ℕ

def finish (u : Cell) : List Cell → Cell
  | [] => u
  | v :: vs => finish v vs

def edges (u : Cell) : List Cell → List (Cell × Cell)
  | [] => []
  | v :: vs => (u,v) :: edges v vs

/-- Only the horizontal step bound is needed for localization. -/
def short (u : Cell) : List Cell → Prop
  | [] => True
  | v :: vs => u.1 ≤ v.1 + 1 ∧ v.1 ≤ u.1 + 1 ∧ short v vs

def side (r : ℕ) (u : Cell) := decide (u.2 < r)
def cross (r : ℕ) (u v : Cell) := xor (side r u) (side r v)

def hits (r : ℕ) (s : ℕ → Bool) (u : Cell) : List Cell → Bool
  | [] => false
  | v :: vs => xor (s u.1 && cross r u v) (hits r s v vs)

private theorem join :
    ∀ a b c d e f : Bool, xor e f = xor c d →
      xor (xor (a && xor b c) e) (xor ((!a) && xor b c) f) = xor b d := by
  decide

/-- The parity of all crossings depends only on the two endpoint heights. -/
theorem splitHits (r : ℕ) (s : ℕ → Bool) (u : Cell) (vs : List Cell) :
    xor (hits r s u vs) (hits r (fun x => !s x) u vs) =
      xor (side r u) (side r (finish u vs)) := by
  induction vs generalizing u with
  | nil => simp [hits, finish]
  | cons v vs ih =>
    exact join (s u.1) (side r u) (side r v) (side r (finish v vs)) _ _ (ih v)

private theorem getHit (r : ℕ) (s : ℕ → Bool) (u : Cell) (vs : List Cell)
    (h : hits r s u vs = true) :
    ∃ a b, (a,b) ∈ edges u vs ∧ a ∈ u :: vs ∧ s a.1 = true ∧ cross r a b = true := by
  induction vs generalizing u with
  | nil => simp [hits] at h
  | cons v vs ih =>
    cases h1 : (s u.1 && cross r u v) with
    | true =>
      obtain ⟨hs, hc⟩ := Bool.and_eq_true _ _ |>.mp h1
      exact ⟨u, v, by simp [edges], by simp, hs, hc⟩
    | false =>
      have h2 : hits r s v vs = true := by simpa [hits, h1] using h
      obtain ⟨a,b,he,ha,hs,hc⟩ := ih v h2
      exact ⟨a,b,List.mem_cons_of_mem _ he,List.mem_cons_of_mem _ ha,hs,hc⟩

private theorem width (u : Cell) (vs : List Cell) (hs : short u vs)
    (a b : Cell) (ha : a ∈ u :: vs) (hb : b ∈ u :: vs) :
    a.1 ≤ b.1 + vs.length := by
  induction vs generalizing u a b with
  | nil => simp at ha hb; subst a; subst b; simp
  | cons v vs ih =>
    obtain ⟨hl, hr, tail⟩ := hs
    rw [List.length_cons]
    rcases List.mem_cons.mp ha with rfl | hta <;>
      rcases List.mem_cons.mp hb with rfl | htb
    · omega
    · have := ih v tail v b (by simp) htb
      omega
    · have := ih v tail a v hta (by simp)
      omega
    · have := ih v tail a b hta htb
      omega

/-- A closed walk with odd left crossings has a crossing edge starting in one
    of at most length-many columns immediately left of the site. -/
theorem localCrossing (c r : ℕ) (u : Cell) (vs : List Cell)
    (hs : short u vs) (closed : finish u vs = u)
    (odd : hits r (fun x => decide (x < c)) u vs = true) :
    ∃ a b, (a,b) ∈ edges u vs ∧ cross r a b = true ∧
      1 ≤ c - a.1 ∧ c - a.1 ≤ vs.length := by
  let s := fun x => decide (x < c)
  have both := splitHits r s u vs
  change hits r s u vs = true at odd
  rw [closed, odd] at both
  have right : hits r (fun x => !s x) u vs = true := by simpa using both
  obtain ⟨a,b,e,ha,hleft,hcross⟩ := getHit r s u vs odd
  obtain ⟨v,_,_,hv,hright,_⟩ := getHit r _ u vs right
  have bound := width u vs hs v a hv ha
  simp [s] at hleft hright
  exact ⟨a,b,e,hcross,by omega,by omega⟩


/-- Overcount the cycles by a column offset and one of four steps per edge. -/
abbrev Code (k : ℕ) := Fin k × (Fin k → Fin 4)

theorem perLength (k : ℕ) (p : ℝ) (mass : Code k → ℝ)
    (each : ∀ i, mass i ≤ p^k) :
    ∑ i, mass i ≤ (k : ℝ) * (4*p)^k := by
  calc
    ∑ i, mass i ≤ ∑ _ : Code k, p^k :=
      sum_le_sum fun i _ => each i
    _ = (k : ℝ) * (4*p)^k := by
      rw [sum_const, card_univ, nsmul_eq_mul]
      simp [Code, Fintype.card_fun, mul_pow, mul_assoc]

/-- A finite telescoping bound, applicable up to any grid-dependent cutoff. -/
theorem loopCost (n : ℕ) (p : ℝ) (pos : 0 ≤ p) (small : 4*p ≤ 1/2)
    (mass : ∀ j : ℕ, Code (j+4) → ℝ)
    (each : ∀ j < n, ∀ i, mass j i ≤ p^(j+4)) :
    ∑ j ∈ range n, ∑ i, mass j i ≤ 10 * (4*p)^4 := by
  let R (j : ℕ) := (2*(j:ℝ)+10) * (4*p)^(j+4)
  have step (j : ℕ) : ((j:ℝ)+4) * (4*p)^(j+4) ≤ R j - R (j+1) := by
    have h : 0 ≤ (2*(j:ℝ)+12) * (4*p)^(j+4) := by positivity
    have a := mul_le_mul_of_nonneg_left small h
    dsimp [R]
    push_cast
    rw [show j + 1 + 4 = j + 4 + 1 by omega, pow_succ (4*p) (j+4)]
    linarith only [a]
  calc
    ∑ j ∈ range n, ∑ i, mass j i ≤ ∑ j ∈ range n, (R j - R (j+1)) := by
      refine sum_le_sum fun j hj => ?_
      have h := perLength (j+4) p (mass j) (each j (mem_range.mp hj))
      push_cast at h
      exact h.trans (step j)
    _ = R 0 - R n := sum_range_sub' R n
    _ ≤ R 0 := sub_le_self _ (by dsimp [R]; positivity)
    _ = 10 * (4*p)^4 := by simp [R]

#print axioms repairCount
#print axioms splitHits
#print axioms localCrossing
#print axioms perLength
#print axioms loopCost

end SquareReads
