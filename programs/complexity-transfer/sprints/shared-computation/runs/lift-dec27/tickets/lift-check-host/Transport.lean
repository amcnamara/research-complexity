import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-! Transport of the full violation vector along edge-disjoint paths.
A single owner per host edge allows both players to duplicate their own inputs.
All path hypotheses are incidence statements, independent of the players.
-/
namespace CheckHost
open Finset
abbrev Bit := ZMod 2
variable {V E X F : Type} [Fintype V] [Fintype E] [Fintype X] [Fintype F]
  [DecidableEq X] [DecidableEq E]

def bd {A B : Type} [Fintype B] (I : A → B → Bit) (w : B → Bit) (x : A) : Bit :=
  ∑ f, I x f * w f

def push (ι : V → X) (z : V → Bit) (x : X) : Bit :=
  ∑ v, if ι v = x then z v else 0

theorem push_total (ι : V → X) (z : V → Bit) : ∑ x, push ι z x = ∑ v, z v := by
  unfold push
  rw [sum_comm]
  simp

-- A path to the common root gives the difference of endpoint unit vectors.
-- Add the paths with coefficients given by the desired boundary.
theorem correction (I : X → F → Bit) (r : X) (path : X → F → Bit)
    (hp : ∀ y x, bd I (path y) x = (if y = x then 1 else 0) - (if r = x then 1 else 0))
    (t : X → Bit) (ht : ∑ y, t y = 0) (x : X) :
    bd I (fun f => ∑ y, t y * path y f) x = t x := by
  calc
    _ = ∑ y, t y * bd I (path y) x := by
      simp only [bd, mul_sum]
      rw [sum_comm]
      exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring
    _ = _ := by
      simp only [hp, mul_sub, sum_sub_distrib, ← sum_mul, ht]
      simp [mul_ite]

def wire (owner : F → Option E) (e : E) (f : F) : Bit :=
  if owner f = some e then 1 else 0

def carry (owner : F → Option E) (z : E → Bit) (f : F) : Bit :=
  (owner f).elim 0 z

omit [Fintype F] in
theorem wire_sum (owner : F → Option E) (z : E → Bit) (f : F) :
    carry owner z f = ∑ e, wire owner e f * z e := by
  unfold carry wire
  cases h : owner f <;> simp [h, ite_mul]

-- H is the source incidence matrix, I the host incidence matrix.
omit [Fintype X] in
theorem transport (H : V → E → Bit) (I : X → F → Bit)
    (ι : V → X) (owner : F → Option E)
    (hp : ∀ e x, bd I (wire owner e) x = push ι (fun v => H v e) x)
    (σ : X → Bit) (τ : V → Bit) (mask : F → Bit)
    (hm : ∀ x, bd I mask x = σ x - push ι τ x)
    (z : E → Bit) (x : X) :
    bd I (fun f => mask f + carry owner z f) x - σ x =
      push ι (fun v => bd H z v - τ v) x := by
  have hd : bd I (carry owner z) x = push ι (bd H z) x := by
    calc
      _ = ∑ e, bd I (wire owner e) x * z e := by
        simp only [bd, wire_sum, mul_sum, sum_mul]
        rw [sum_comm]
        exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => by ring
      _ = _ := by
        simp only [hp]
        simp only [push, bd, sum_mul]
        rw [sum_comm]
        apply sum_congr rfl
        intro v _
        by_cases h : ι v = x <;> simp [h]
  have hs : push ι (fun v => bd H z v - τ v) x = push ι (bd H z) x - push ι τ x := by
    unfold push
    rw [← sum_sub_distrib]
    apply sum_congr rfl
    intro v _
    by_cases h : ι v = x <;> simp [h]
  have ha : bd I (fun f => mask f + carry owner z f) x =
      bd I mask x + bd I (carry owner z) x := by simp [bd, mul_add, sum_add_distrib]
  rw [ha, hm, hd, hs]
  ring

omit [Fintype X] in
theorem decode (ι : V → X) (name : X → V) (hn : Function.LeftInverse name ι)
    (z : V → Bit) (x : X) (hx : push ι z x ≠ 0) : z (name x) ≠ 0 := by
  intro h
  apply hx
  apply sum_eq_zero
  intro v _
  split
  · next hv => rwa [← hv, hn v] at h
  · rfl

def row (owner : F → Option E) (a : E → Bool) (f : F) : Bool :=
  (owner f).elim false a

def col (owner : F → Option E) (mask : F → Bit) (b : E → Bool → Bit)
    (f : F) (i : Bool) : Bit :=
  mask f + (owner f).elim 0 (fun e => b e i)

omit [Fintype E] [Fintype F] [DecidableEq E] in
theorem index_value (owner : F → Option E) (mask : F → Bit)
    (a : E → Bool) (b : E → Bool → Bit) (f : F) :
    col owner mask b f (row owner a f) = mask f + carry owner (fun e => b e (a e)) f := by
  unfold col row carry
  cases owner f <;> rfl

theorem ip_value (i : Bool) (b : Bool → Bit) :
    ∑ j, (if j = i then (1 : Bit) else 0) * b j = b i := by simp [ite_mul]

-- Number children before parents. Use the very same indices after pullback.
structure Cover {A B C : Type} (R : A → B → C → Prop) (n : ℕ) where
  rows : Fin n → Set A
  cols : Fin n → Set B
  root : Fin n
  allRows : ∀ a, a ∈ rows root
  allCols : ∀ b, b ∈ cols root
  step : ∀ i, (∃ c, ∀ a ∈ rows i, ∀ b ∈ cols i, R a b c) ∨
    ∃ j k, j < i ∧ k < i ∧ ∀ a ∈ rows i, ∀ b ∈ cols i,
      (a ∈ rows j ∧ b ∈ cols j) ∨ (a ∈ rows k ∧ b ∈ cols k)

def pullback {A B C P Q S : Type} {n : ℕ} {R : A → B → C → Prop}
    {T : P → Q → S → Prop} (G : Cover R n)
    (f : P → A) (g : Q → B) (h : C → S)
    (valid : ∀ p q c, R (f p) (g q) c → T p q (h c)) : Cover T n where
  rows i := f ⁻¹' G.rows i
  cols i := g ⁻¹' G.cols i
  root := G.root
  allRows p := G.allRows (f p)
  allCols q := G.allCols (g q)
  step i := by
    rcases G.step i with ⟨c, hc⟩ | ⟨j,k,hj,hk,hcov⟩
    · exact Or.inl ⟨h c, fun p hp q hq => valid p q c (hc (f p) hp (g q) hq)⟩
    · exact Or.inr ⟨j,k,hj,hk, fun p hp q hq => hcov (f p) hp (g q) hq⟩

#print axioms pullback
#print axioms push_total
#print axioms correction
#print axioms transport
#print axioms decode
#print axioms index_value
#print axioms ip_value
end CheckHost
