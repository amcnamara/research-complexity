import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

open Finset

namespace MovingPins

variable {I : Type} [DecidableEq I]

def clamp (e : I → Bool) (s : Finset I) (x : I → Bool) (i : I) :=
  if i ∈ s ∧ e i = false then false else x i

def ones (e : I → Bool) (s : Finset I) (x : I → Bool) :=
  ∀ i ∈ s, e i = true → x i = true

theorem clampMono (e : I → Bool) (s : Finset I) :
    Monotone (clamp e s) := by
  intro x y h i
  unfold clamp
  split
  · exact le_rfl
  · exact h i

theorem testMono (e : I → Bool) (s : Finset I) (T : (I → Bool) → Prop)
    (h : Monotone T) :
    Monotone (fun x => ones e s x ∧ T (clamp e s x)) := by
  intro x y hxy hx
  obtain ⟨h₁,h₂⟩ := hx
  refine ⟨fun i hi he => ?_, h (clampMono _ _ hxy) h₂⟩
  have hl := hxy i
  rw [h₁ i hi he] at hl
  exact le_antisymm (by cases y i <;> decide) hl

theorem pin (e : I → Bool) (s : Finset I) (T fail : (I → Bool) → Prop)
    (down : ∀ x y, y ≤ x → fail x → fail y)
    (good : T e)
    (transfer : (ones e s e ∧ T (clamp e s e)) →
      ∃ f, fail f ∧ ones e s f ∧ T (clamp e s f)) :
    ∃ y, fail y ∧ T y ∧ ∀ i ∈ s, y i = e i := by
  have r : clamp e s e = e := by
    funext i
    unfold clamp
    split
    · next h => exact h.2.symm
    · rfl
  obtain ⟨f,hf,hp,ht⟩ := transfer ⟨fun _ _ h => h, r.symm ▸ good⟩
  have sub : clamp e s f ≤ f := by
    intro i
    unfold clamp
    split
    · exact Bool.false_le _
    · exact le_rfl
  refine ⟨_, down _ _ sub hf, ht, ?_⟩
  intro i hi
  cases h : e i with
  | false => simp [clamp, hi, h]
  | true => simp [clamp, hi, h, hp _ hi h]

/-- A forward and a reverse link force room in the actual NOT word. -/
theorem rise (x y z : ℕ) (first : 2*x+1 ≤ 2*y) (second : 2*y ≤ 2*z+1) :
    x+1 ≤ z := by omega

/-- There is no disjointness assumption on the selected center intervals. -/
theorem slide (p : ℕ → ℕ) (n w : ℕ) :
    (∑ i ∈ range n, p (i+w)) + (∑ i ∈ range w, p i) =
    (∑ i ∈ range n, p i) + (∑ i ∈ range w, p (i+n)) := by
  simp_rw [Nat.add_comm _ w, Nat.add_comm _ n]
  rw [add_comm, ← sum_range_add, ← sum_range_add, Nat.add_comm w n]

theorem slidingBound (p : ℕ → ℕ) (n w K : ℕ)
    (small : ∀ i, p i ≤ K) (mon : Monotone p)
    (s : Finset ℕ) (sub : s ⊆ range n)
    (riseOn : ∀ i ∈ s, p i + 1 ≤ p (i+w)) :
    s.card ≤ w*K := by
  classical
  have h : ∀ i ∈ range n, p i + (if i ∈ s then 1 else 0) ≤ p (i+w) := by
    intro i _
    split
    · exact riseOn _ (by assumption)
    · exact (Nat.add_zero _).trans_le (mon (Nat.le_add_right i w))
  have h₁ := sum_le_sum h
  rw [sum_add_distrib, ← sum_filter, filter_mem_eq_inter, inter_eq_right.mpr sub,
      sum_const] at h₁
  simp at h₁
  have h₂ : (∑ i ∈ range w, p (i+n)) ≤ w*K := by
    calc
      _ ≤ ∑ _i ∈ range w, K := sum_le_sum (fun _ _ => small _)
      _ = _ := by simp
  have h₃ := slide p n w
  omega

/-- Combine the three exceptional counts with the sliding bound. -/
theorem aggregate (N h n w K b V W cert miss : ℕ)
    (all : h*n ≤ cert + miss)
    (good : cert ≤ h*(w*K) + (N+1)*V + 2*b*h*W) :
    h*n ≤ h*(w*K) + (N+1)*V + 2*b*h*W + miss := by omega

def mux (lo hi f c : Bool) : Bool :=
  ((lo && !hi) && f) || (!(lo && !hi) && c)

omit [DecidableEq I] in
theorem masked (lo hi f : Bool) (x : I → Bool) (C : (I → Bool) → Bool) :
    mux lo hi f (C (fun i => !(lo && !hi) && x i)) =
      if lo && !hi then f else C x := by
  cases lo <;> cases hi <;> simp [mux]

#print axioms clampMono
#print axioms testMono
#print axioms pin
#print axioms rise
#print axioms slide
#print axioms slidingBound
#print axioms aggregate
#print axioms masked
end MovingPins
