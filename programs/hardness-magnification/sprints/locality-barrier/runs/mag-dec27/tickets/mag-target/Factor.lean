import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Nonnegative factors for shifted Hamming distance on edited tree outputs.
All shifts are real. The hypotheses expose the model-specific gate counts,
prices, and coverage needed from the application. -/
namespace EditedTrees
open Finset
variable {X Y I K L S : Type} [Fintype I] [Fintype K] [Fintype L]

def Factors (K : Type) [Fintype K] (A : X → Y → ℝ) : Prop :=
  ∃ (u : X → K → ℝ) (v : K → Y → ℝ),
    (∀ x k, 0 ≤ u x k) ∧ (∀ k y, 0 ≤ v k y) ∧
      ∀ x y, A x y = ∑ k, u x k * v k y

theorem addFactors {A B : X → Y → ℝ} (a : Factors K A) (b : Factors L B) :
    Factors (K ⊕ L) (fun x y => A x y + B x y) := by
  obtain ⟨u,v,hu,hv,ha⟩ := a
  obtain ⟨w,z,hw,hz,hb⟩ := b
  refine ⟨fun x => Sum.elim (u x) (w x), Sum.elim v z, ?_, ?_, ?_⟩
  · rintro x (k|l)
    · exact hu x k
    · exact hw x l
  · rintro (k|l) y
    · exact hv k y
    · exact hz l y
  · intro x y
    simp only [Fintype.sum_sum_type, Sum.elim_inl, Sum.elim_inr, ha x y, hb x y]

theorem singleFactor (a : X → ℝ) (b : Y → ℝ)
    (ha : ∀ x, 0 ≤ a x) (hb : ∀ y, 0 ≤ b y) :
    Factors Unit (fun x y => a x * b y) := by
  exact ⟨fun x _ => a x, fun _ y => b y, fun x _ => ha x, fun _ y => hb y,
    by intros; simp⟩

def mismatch (a b : Bool) : ℝ := if a = b then 0 else 1
def dist (x y : I → Bool) : ℝ := ∑ i, mismatch (x i) (y i)
def edit (b c x : Bool) : ℝ := if c = b ∧ x ≠ c then 2 else 0
def same (b y : Bool) : ℝ := if b = y then 1 else 0

theorem bit (c x y : Bool) :
    mismatch x y = mismatch c y - mismatch c x +
      edit false c x * same false y + edit true c x * same true y := by
  cases c <;> cases x <;> cases y <;> simp [mismatch, edit, same] <;> norm_num

def repair (b : Bool) (c x y : I → Bool) : ℝ :=
  ∑ i, edit b (c i) (x i) * same b (y i)

theorem correct (c x y : I → Bool) :
    dist x y = dist c y - dist c x + repair false c x y + repair true c x y := by
  unfold dist repair
  rw [← sum_sub_distrib, ← sum_add_distrib, ← sum_add_distrib]
  exact sum_congr rfl (fun i _ => bit (c i) (x i) (y i))

theorem repairFactors (b : Bool) (c x : X → I → Bool) (y : Y → I → Bool) :
    Factors I (fun r s => repair b (c r) (x r) (y s)) := by
  refine ⟨fun r i => edit b (c r i) (x r i), fun i s => same b (y s i), ?_, ?_, by intros; rfl⟩
  · intros; simp only [edit]; split <;> norm_num
  · intros; simp only [same]; split <;> norm_num

/-- The same two factors per coordinate handle edits of every center. -/
theorem extend (c x : X → I → Bool) (y : Y → I → Bool) (p : Y → ℝ)
    (t ε : ℝ) (hε' : ε ≤ 1)
    (hx : ∀ r, dist (c r) (x r) ≤ t) (hy : ∀ s, t + 1 ≤ p s)
    (hc : Factors K (fun r s => dist (c r) (y s) - p s)) :
    Factors ((((K ⊕ Unit) ⊕ Unit) ⊕ I) ⊕ I) (fun r s => dist (x r) (y s) - ε) := by
  have row := singleFactor (fun r => t - dist (c r) (x r)) (fun _ : Y => (1:ℝ))
    (fun r => sub_nonneg.mpr (hx r)) (fun _ => zero_le_one)
  have col := singleFactor (fun _ : X => (1:ℝ)) (fun s => p s - t - ε)
    (fun _ => zero_le_one) (fun s => by dsimp; linarith [hy s])
  have h := addFactors (addFactors (addFactors (addFactors hc row) col)
    (repairFactors false c x y)) (repairFactors true c x y)
  convert h using 1
  funext r s
  rw [correct (c r) (x r) (y s)]
  ring


section Decisions
variable [DecidableEq K]

def mark (k i : K) : ℝ := if k = i then 1 else 0

/-- A leaf pays its local loss. A fork adds the two child losses.
Every action has the indicated reduced cost against the shared state prices.
The last index records the row's action counts, with multiplicities. -/
inductive Trace (p : S → Y → ℝ) (v : K → Y → ℝ) :
    S → (Y → ℝ) → (K → ℝ) → Prop where
  | leaf (s : S) (a : K) (loss : Y → ℝ)
      (price : ∀ y, v a y = loss y - p s y) :
      Trace p v s loss (mark a)
  | fork (s l r : S) (a : K) {f g : Y → ℝ} {u w : K → ℝ}
      (left : Trace p v l f u) (right : Trace p v r g w)
      (price : ∀ y, v a y = p l y + p r y - p s y) :
      Trace p v s (fun y => f y + g y) (fun k => mark a k + u k + w k)

theorem telescope {p : S → Y → ℝ} {v : K → Y → ℝ} {s : S}
    {f : Y → ℝ} {u : K → ℝ} (tr : Trace p v s f u) :
    (∀ i, 0 ≤ u i) ∧ ∀ y, f y - p s y = ∑ i, u i * v i y := by
  induction tr with
  | leaf s a loss price =>
    constructor
    · intro i; unfold mark; split <;> norm_num
    · intro y; simp [mark, ite_mul, price]
  | fork s l r a left right price ihl ihr =>
    constructor
    · intro i
      have hm : 0 ≤ mark a i := by unfold mark; split <;> norm_num
      exact add_nonneg (add_nonneg hm (ihl.1 i)) (ihr.1 i)
    · intro y
      simp only [add_mul, sum_add_distrib, ← ihl.2 y, ← ihr.2 y]
      simp [mark, ite_mul, price]
      ring

theorem shifted (c x : X → I → Bool) (y : Y → I → Bool)
    (p : S → Y → ℝ) (root : S) (v : K → Y → ℝ) (u : X → K → ℝ)
    (t ε : ℝ) (hε : ε ≤ 1)
    (hx : ∀ r, dist (c r) (x r) ≤ t) (hy : ∀ s, t + 1 ≤ p root s)
    (hv : ∀ k s, 0 ≤ v k s)
    (tr : ∀ r, Trace p v root (fun s => dist (c r) (y s)) (u r)) :
    Factors ((((K ⊕ Unit) ⊕ Unit) ⊕ I) ⊕ I) (fun r s => dist (x r) (y s) - ε) := by
  apply extend c x y (p root) t ε hε hx hy
  exact ⟨u,v,fun r => (telescope (tr r)).1,hv,fun r => (telescope (tr r)).2⟩
end Decisions

/-- Arithmetic budget. b is the chunk width and q the number of chunks.
s counts address splits and t counts point edits. -/
theorem budget (n b q s t : ℕ) (hn : 16 ≤ n) (hb : 16 ≤ b) (hpow : 2^b ≤ n)
    (hq : q * b ≤ 2*n) (hs : 8*s ≤ n^2) (ht : 8*t ≤ n*b) :
    n + 2 + 3*s + q * (2 * 2^b) + t*q + 4 ≤ n^2 := by
  have hq' : 8*q ≤ n := by nlinarith [Nat.mul_le_mul_left q hb]
  have hd := Nat.mul_le_mul_left q hpow
  have he := Nat.mul_le_mul_right q ht
  have hf := Nat.mul_le_mul_left n hq
  have hg := Nat.mul_le_mul_right n hq'
  nlinarith [Nat.mul_le_mul_left n hn]

#print axioms shifted
#print axioms budget
end EditedTrees
