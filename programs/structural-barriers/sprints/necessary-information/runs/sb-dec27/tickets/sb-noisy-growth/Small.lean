import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Weighted cube version of the local-to-global step in reports.md.
The index type can distinguish several occurrences in the same row.
The constraints are arbitrary affine functions with bounded slopes. -/

noncomputable section
namespace JointReport

structure Law (Ω : Type*) [Fintype Ω] where
  wt : Ω → ℝ
  pos : ∀ r, 0 ≤ wt r
  mass : ∑ r, wt r = 1

variable {Ω ι : Type*} [Fintype Ω] (p : Law Ω)

-- Finite expectation notation as in the earlier pair estimate.
def avg (f : Ω → ℝ) := ∑ r, p.wt r * f r

lemma mono {f g : Ω → ℝ} (h : ∀ r, f r ≤ g r) : avg p f ≤ avg p g :=
  Finset.sum_le_sum fun r _ => mul_le_mul_of_nonneg_left (h r) (p.pos r)

lemma const (a : ℝ) : avg p (fun _ => a) = a := by
  rw [avg, ← Finset.sum_mul, p.mass, one_mul]

lemma scale (a : ℝ) (f : Ω → ℝ) :
    avg p (fun r => a * f r) = a * avg p f := by
  simp only [avg, Finset.mul_sum]
  exact Finset.sum_congr rfl fun _ _ => mul_left_comm ..

lemma plus (f g : Ω → ℝ) :
    avg p (fun r => f r + g r) = avg p f + avg p g := by
  simp [avg, mul_add, Finset.sum_add_distrib]

lemma minus (f g : Ω → ℝ) :
    avg p (fun r => f r - g r) = avg p f - avg p g := by
  simp [avg, mul_sub, Finset.sum_sub_distrib]

def Cube (v : Ω → ℝ) := ∀ r, -1 ≤ v r ∧ v r ≤ 1

def clip (x : ℝ) := max (-1) (min 1 x)

lemma clips (x : ℝ) : -1 ≤ clip x ∧ clip x ≤ 1 :=
  ⟨le_max_left .., max_le (by norm_num) (min_le_left ..)⟩

lemma closer (x y : ℝ) (hy : -1 ≤ y ∧ y ≤ 1) :
    (clip x - y)^2 ≤ (x - y)^2 := by
  unfold clip
  rcases le_total 1 x with h | h
  · rw [min_eq_left h, max_eq_right (by norm_num : (-1:ℝ) ≤ 1)]
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hy.2), sq_nonneg (x-1)]
  rw [min_eq_right h]
  rcases le_total x (-1) with h' | h'
  · rw [max_eq_left h']
    nlinarith [mul_nonneg (sub_nonneg.mpr h') (sub_nonneg.mpr hy.1), sq_nonneg (x+1)]
  rw [max_eq_right h']

lemma scalar (x y a : ℝ) (hy : -1 ≤ y ∧ y ≤ 1) (ha : -1 ≤ a ∧ a ≤ 1) :
    (clip (x+a/10) - y)^2 ≤ (x-y)^2 - (1/5)*(a*y-a*x) + 1/100 := by
  refine (closer _ y hy).trans ?_
  nlinarith [mul_nonneg (sub_nonneg.mpr ha.1) (sub_nonneg.mpr ha.2)]

structure Test (Ω : Type*) where
  slope : Ω → ℝ
  bounded : Cube slope
  offset : ℝ

def corr (a : Test Ω) (v : Ω → ℝ) :=
  a.offset + avg p (fun r => a.slope r * v r)

def distSq (v u : Ω → ℝ) := avg p (fun r => (v r - u r)^2)

def step (a : Test Ω) (v : Ω → ℝ) := fun r => clip (v r + a.slope r / 10)

lemma drop (a : Test Ω) (v u : Ω → ℝ) (hu : Cube u) (c : ℝ)
    (miss : corr p a v < c - 1/10) (fit : c ≤ corr p a u) :
    distSq p (step a v) u < distSq p v u - 1/100 := by
  have h := mono p fun r => scalar (v r) (u r) (a.slope r) (hu r) (a.bounded r)
  rw [plus, minus, const, scale, minus] at h
  unfold corr at miss fit
  unfold distSq step
  linarith only [h, miss, fit]

lemma start (u : Ω → ℝ) (hu : Cube u) : distSq p (fun _ => 0) u ≤ 1 := by
  refine (mono p (g := fun _ => 1) ?_).trans (const p 1).le
  intro r
  change (0 - u r)^2 ≤ 1
  nlinarith only [mul_nonneg (sub_nonneg.mpr (hu r).1) (sub_nonneg.mpr (hu r).2)]

lemma nonneg (v u : Ω → ℝ) : 0 ≤ distSq p v u :=
  (const p 0).ge.trans (mono p fun _ => sq_nonneg _)

/-- Any 100 occurrences suffice. The certificate may depend on earlier updates,
and feasibility of the witness is only invoked after the sequence is chosen. -/
theorem small (A : ι → Test Ω) (c : ℝ)
    (loc : ∀ J : Finset ι, J.card ≤ 100 →
      ∃ u, Cube u ∧ ∀ i ∈ J, c ≤ corr p (A i) u) :
    ∃ v, Cube v ∧ ∀ i, c - 1/10 ≤ corr p (A i) v := by
  classical
  by_contra h
  have miss (v : Ω → ℝ) (hv : Cube v) : ∃ i, corr p (A i) v < c - 1/10 := by
    by_contra hn
    exact h ⟨v, hv, fun i => le_of_not_gt fun hi => hn ⟨i, hi⟩⟩
  have trace (k : ℕ) : ∃ (J : Finset ι) (v : Ω → ℝ), J.card ≤ k ∧ Cube v ∧
      ∀ u, Cube u → (∀ i ∈ J, c ≤ corr p (A i) u) →
        distSq p v u ≤ 1 - (k:ℝ)/100 := by
    induction k with
    | zero =>
      refine ⟨∅, fun _ => 0, by simp, fun _ => by norm_num, ?_⟩
      intro u hu _
      simpa using start p u hu
    | succ k ih =>
      obtain ⟨J, v, size, hv, bound⟩ := ih
      obtain ⟨i, hi⟩ := miss v hv
      refine ⟨insert i J, step (A i) v,
        (Finset.card_insert_le ..).trans (Nat.succ_le_succ size), fun _ => clips _, ?_⟩
      intro u hu fit
      have prev := bound u hu fun j hj => fit j (Finset.mem_insert_of_mem hj)
      have dec := drop p _ _ _ hu c hi (fit i (Finset.mem_insert_self ..))
      push_cast
      linarith
  obtain ⟨J, v, size, hv, bound⟩ := trace 99
  obtain ⟨i, hi⟩ := miss v hv
  obtain ⟨u, hu, fit⟩ := loc (insert i J)
    ((Finset.card_insert_le ..).trans (Nat.succ_le_succ size))
  have prev := bound u hu fun j hj => fit j (Finset.mem_insert_of_mem hj)
  have dec := drop p _ _ _ hu c hi (fit i (Finset.mem_insert_self ..))
  norm_num at prev
  linarith [nonneg p (step (A i) v) u]

#print axioms drop
#print axioms small
end JointReport
