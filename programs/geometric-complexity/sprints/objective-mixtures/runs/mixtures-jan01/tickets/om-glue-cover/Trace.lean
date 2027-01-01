import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixtureTrace

open Finset
noncomputable section

variable {I J : Type*} [DecidableEq I] [Fintype J]

def mix (p a b : ℝ) := (1-p)*a+p*b

theorem mix_le {p a b c d : ℝ} (hp : 0 ≤ p) (hq : p ≤ 1) (ha : a ≤ c) (hb : b ≤ d) :
    mix p a b ≤ mix p c d :=
  add_le_add (mul_le_mul_of_nonneg_left ha (by linarith)) (mul_le_mul_of_nonneg_left hb hp)

theorem identity (p a b : ℝ) :
    mix p (a^2) (b^2) = (mix p a b)^2 + p*(1-p)*(a-b)^2 := by unfold mix; ring

theorem convex {p : ℝ} (hp : 0 ≤ p) (hq : p ≤ 1) (a b : ℝ) :
    (mix p a b)^2 ≤ mix p (a^2) (b^2) := by
  rw [identity]
  exact le_add_of_nonneg_right (mul_nonneg (mul_nonneg hp (by linarith)) (sq_nonneg _))

abbrev State (I : Type*) := I → Bool
def bit (i : I) (v : Bool) (s : State I) : State I := Function.update s i v

def avg (p : ℝ) : List I → (State I → ℝ) → State I → ℝ
  | [], f, s => f s
  | i::l, f, s => avg p l (fun x => mix p (f (bit i false x)) (f (bit i true x))) s

theorem shift_le {p : ℝ} (hp : 0 ≤ p) (hq : p ≤ 1) (l : List I)
    (f g : State I → ℝ) (c : ℝ) (s : State I) (h : ∀ x, f x ≤ g x + c) :
    avg p l f s ≤ avg p l g s + c := by
  induction l generalizing f g with
  | nil => exact h s
  | cons i l ih =>
    apply ih
    intro x
    refine (mix_le hp hq (h (bit i false x)) (h (bit i true x))).trans_eq ?_
    unfold mix; ring

def sq (u : J → ℝ) : ℝ := ∑ j, (u j)^2

theorem mix_sq (p : ℝ) (a b : J → ℝ) :
    mix p (sq a) (sq b) = sq (fun j => mix p (a j) (b j)) + p*(1-p)*sq (a-b) := by
  unfold sq
  simp only [mix, Pi.sub_apply, mul_sum, ← sum_add_distrib]
  apply sum_congr rfl
  intro j _
  ring

def integrate (p : ℝ) (i : I) (f : State I → J → ℝ) (s : State I) (j : J) :=
  mix p (f (bit i false s) j) (f (bit i true s) j)

def oscillation (f : State I → J → ℝ) (i : I) (s : State I) :=
  sq (f (bit i false s) - f (bit i true s))

theorem comm (s : State I) (i k : I) (a b : Bool) (hne : k ≠ i) :
    bit i a (bit k b s) = bit k b (bit i a s) := by
  ext j
  by_cases hi : j = i
  · subst j; simp [bit, hne.symm]
  · by_cases hk : j = k
    · subst j; simp [bit, hne]
    · simp [bit, hi, hk]

theorem reduce_bound {p : ℝ} (hp : 0 ≤ p) (hq : p ≤ 1)
    (f : State I → J → ℝ) (i k : I) (h : k ≠ i) (u : ℝ)
    (hb : ∀ s, oscillation f k s ≤ u) (s : State I) :
    oscillation (integrate p i f) k s ≤ u := by
  have he :
      integrate p i f (bit k false s) - integrate p i f (bit k true s) =
        fun j => mix p ((f (bit k false (bit i false s)) - f (bit k true (bit i false s))) j)
          ((f (bit k false (bit i true s)) - f (bit k true (bit i true s))) j) := by
    funext j
    simp only [integrate, Pi.sub_apply, comm s i k _ _ h, mix]
    ring
  unfold oscillation
  rw [he]
  have hl := mix_le hp hq (hb (bit i false s)) (hb (bit i true s))
  unfold oscillation at hl
  rw [mix_sq] at hl
  refine (le_add_of_nonneg_right (mul_nonneg (mul_nonneg hp (sub_nonneg.mpr hq))
    (by unfold sq; exact sum_nonneg (fun _ _ => sq_nonneg _)))).trans (hl.trans_eq ?_)
  unfold mix; ring

/-- Independent block assignment with exact Bernoulli probability.
    The output entries may move together under a block change. -/
theorem variance {p : ℝ} (hp : 0 ≤ p) (hq : p ≤ 1) (l : List I) (hl : l.Nodup)
    (f : State I → J → ℝ) (cost : I → ℝ)
    (hb : ∀ i ∈ l, ∀ x, oscillation f i x ≤ cost i) (s : State I) :
    avg p l (fun x => sq (f x)) s ≤
      sq (fun j => avg p l (fun x => f x j) s) + p*(1-p)*(l.map cost).sum := by
  induction l generalizing f with
  | nil => simp [avg]
  | cons i l ih =>
    obtain ⟨hi, hl⟩ := List.nodup_cons.mp hl
    have hnext : ∀ k ∈ l, ∀ x, oscillation (integrate p i f) k x ≤ cost k := by
      intro k hk
      exact reduce_bound hp hq f i k (by rintro rfl; contradiction) _
        (hb k (List.mem_cons_of_mem _ hk))
    have hs := ih hl (integrate p i f) hnext
    have hg : ∀ x, mix p (sq (f (bit i false x))) (sq (f (bit i true x))) ≤
        sq (integrate p i f x) + p*(1-p)*cost i := by
      intro x
      rw [mix_sq]
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_left (hb i (by simp) x)
        (mul_nonneg hp (sub_nonneg.mpr hq)))
    refine (shift_le hp hq l _ _ _ s hg).trans ((add_le_add hs le_rfl).trans_eq ?_)
    simp only [avg, integrate, List.map_cons, List.sum_cons]
    ring


/-- The signed matching law has diagonal covariance on matrix entries.
    This identity only needs those second moments. -/
theorem moments {Ω : Type*} [Fintype Ω] [DecidableEq J] (p : Ω → ℝ)
    (r : Ω → J → ℝ) (d : ℝ) (m : ∀ i j, ∑ z, p z * (r z i*r z j) =
      if i = j then d else 0) (c : J → ℝ) :
    ∑ z, p z * (∑ i, r z i * c i)^2 = d * sq c := by
  simp only [pow_two, sum_mul, mul_sum]
  rw [sum_comm]
  unfold sq
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  have h (j : J) :
      ∑ z, p z * (r z j*c j * (r z i*c i)) =
        (if i = j then d else 0) * (c i*c j) := by
    rw [← m i j, sum_mul]
    apply sum_congr rfl
    intro z _
    ring
  simp_rw [h]
  simp [ite_mul, pow_two]

theorem reflect (a b : ℝ) : (a+b)^2 ≤ 2*(a^2+b^2) ∧ 4*(a*b) ≤ (a+b)^2 := by
  constructor <;> nlinarith [sq_nonneg (a-b)]

#print axioms mix_sq
#print axioms reduce_bound
#print axioms variance
#print axioms moments
#print axioms reflect
end
end MixtureTrace
