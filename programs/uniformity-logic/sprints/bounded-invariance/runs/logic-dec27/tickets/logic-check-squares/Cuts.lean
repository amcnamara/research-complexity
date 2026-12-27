import Mathlib.Dynamics.PeriodicPts.Lemmas
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

/-!
Every cell can be reached from a corner, before imposing balance or coordinates.
The sign hypotheses are consequences of the two finite transition tables.
No bound on the digits beyond positivity, or on the carries, is needed here.
-/
namespace CornerCheck
open Function Finset

variable {C : Type}

structure Signs (f : C → C) (cut : C → Prop) (s : C → ℤ) : Prop where
  first : ∀ x, cut x → s x ≤ 0
  last : ∀ x, cut (f x) → 0 ≤ s x
  step : ∀ x, ¬cut (f x) →
    (s x < 0 ∧ s (f x) ≤ 0) ∨ (0 ≤ s x ∧ 0 < s (f x))

def Miss (f : C → C) (cut : C → Prop) (x : C) : Prop :=
  ∀ i : ℕ, ¬cut (f^[i] x)

variable {f g : C → C} {P Q : C → Prop} {x : C} {s t : C → ℤ}

lemma along (fix : ∀ a, P (g a) ↔ P a) (x : C) (i : ℕ) :
    P (g^[i] x) ↔ P x := by
  induction i with
  | zero => rfl
  | succ i ih => rw [iterate_succ_apply', fix, ih]

lemma Miss.shift (m : Miss f P x) (i : ℕ) : Miss f P (f^[i] x) := by
  intro j
  rw [← iterate_add_apply]
  exact m _

lemma Miss.across (m : Miss f P x) (comm : Function.Commute f g)
    (fix : ∀ a, P (g a) ↔ P a) (j : ℕ) : Miss f P (g^[j] x) := by
  intro i
  rw [comm.iterate_iterate i j x, along fix]
  exact m _

variable [Finite C]

lemma Miss.nonzero (m : Miss f P x) (inj : Injective f) (sf : Signs f P s) :
    s x ≠ 0 := by
  intro zero
  have pos (n : ℕ) : 0 < s (f^[n+1] x) := by
    induction n with
    | zero =>
      have h := sf.step x (m 1)
      rw [iterate_one]
      omega
    | succ i ih =>
      have h := m (i+1+1)
      rw [iterate_succ_apply'] at h ⊢
      have a := sf.step _ h
      omega
  obtain ⟨n, hn, ret⟩ := inj.mem_periodicPts x
  obtain ⟨a, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
  have e : f^[a+1] x = x := ret
  have p := pos a
  rw [e, zero] at p
  exact lt_irrefl _ p

lemma noCuts (inj : Injective f) (sf : Signs f P s)
    (nz : ∀ i : ℕ, s (f^[i] x) ≠ 0) : Miss f P x := by
  intro i cut
  let y := f^[i] x
  have nonzero (n : ℕ) : s (f^[n] y) ≠ 0 := by
    dsimp [y]
    rw [← iterate_add_apply]
    exact nz _
  have cont (n : ℕ) : s (f^[n] y) < 0 ∧ ¬P (f (f^[n] y)) := by
    induction n with
    | zero =>
      have a := sf.first y cut
      have b : s y ≠ 0 := nonzero 0
      have neg : s y < 0 := by omega
      exact ⟨neg, fun h => (not_le_of_gt neg) (sf.last y h)⟩
    | succ i ih =>
      have a := sf.step _ ih.2
      have b := nonzero (i+1)
      rw [iterate_succ_apply'] at b ⊢
      have neg : s (f (f^[i] y)) < 0 := by omega
      exact ⟨neg, fun h => (not_le_of_gt neg) (sf.last _ h)⟩
  obtain ⟨n, hn, ret⟩ := inj.mem_periodicPts y
  obtain ⟨a, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
  have e : f^[a+1] y = y := ret
  rw [iterate_succ_apply'] at e
  apply (cont a).2
  rw [e]
  exact cut

lemma Miss.other (m : Miss f P x) (fi : Injective f) (gi : Injective g)
    (comm : Function.Commute f g) (fix : ∀ a, P (g a) ↔ P a)
    (sf : Signs f P s) (sg : Signs g Q t) (same : ∀ a, s a ≠ 0 → t a ≠ 0) :
    Miss g Q x :=
  noCuts gi sg fun i => same _ ((m.across comm fix i).nonzero fi sf)

-- A periodic sequence of positive row sums cannot follow these two updates.
theorem noLoop (S : ℕ → ℤ) (start : 0 < S 0)
    (step : ∀ j, 2 * S j = S (j+1) ∨ S j = 3 * S (j+1))
    (n : ℕ) (hn : 0 < n) (close : S n = S 0) : False := by
  have records (m : ℕ) :
      ∃ a b : ℕ, a + b = m ∧ 2^a * S 0 = 3^b * S m := by
    induction m with
    | zero => exact ⟨0, 0, rfl, by simp⟩
    | succ m ih =>
      obtain ⟨a, b, total, eq⟩ := ih
      rcases step m with e | e
      · refine ⟨a+1, b, by omega, ?_⟩
        rw [pow_succ, ← e]
        calc
          _ = 2 * (2^a * S 0) := by ring
          _ = _ := by rw [eq]; ring
      · refine ⟨a, b+1, by omega, ?_⟩
        rw [pow_succ, eq, e, mul_assoc]
  obtain ⟨a, b, total, eq⟩ := records n
  rw [close] at eq
  have powers := mul_right_cancel₀ start.ne' eq
  cases a with
  | zero =>
    obtain ⟨b, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show b ≠ 0 by omega)
    rw [pow_zero, pow_succ] at powers
    omega
  | succ a =>
    have odd : Odd ((3 : ℤ)^b) := Odd.pow (show Odd (3 : ℤ) from ⟨1, rfl⟩)
    obtain ⟨k, hk⟩ := odd
    rw [pow_succ] at powers
    omega

structure Fields (C : Type) where
  h : C → C
  v : C → C
  hi : Injective h
  vi : Injective v
  comm : Function.Commute h v
  X : C → Prop
  Y : C → Prop
  fixX : ∀ a, X (v a) ↔ X a
  fixY : ∀ a, Y (h a) ↔ Y a
  sign : C → ℤ
  horiz : Signs h X sign
  vert : Signs v Y (fun a => -sign a)
  D : C → ℤ
  pos : ∀ a, 0 < D a
  p : C → ℤ
  q : C → ℤ
  pair : ∀ a, (p a = 2 ∧ q a = 1) ∨ (p a = 1 ∧ q a = 3)
  A : C → ℤ
  B : C → ℤ
  pass : ∀ a, ¬X (h a) → p (h a) = p a ∧ q (h a) = q a ∧ B a = A (h a)
  carry : ∀ a, ¬Y (v a) → p a * D a - q a * D (v a) = B a - A a

namespace Fields
variable (r : Fields C)
def row (w : ℕ) (a : C) : ℤ := ∑ i ∈ range w, r.D (r.h^[i] a)

omit [Finite C] in
lemma rowPositive (w : ℕ) (hw : 0 < w) (a : C) : 0 < r.row w a := by
  unfold row
  obtain ⟨n, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hw.ne'
  induction n with
  | zero => simpa using r.pos a
  | succ n ih =>
    rw [sum_range_succ]
    exact add_pos (ih (by omega)) (r.pos _)

lemma rowStep (a : C) (miss : Miss r.h r.X a) (w : ℕ) (ret : r.h^[w] a = a) :
    2 * r.row w a = r.row w (r.v a) ∨ r.row w a = 3 * r.row w (r.v a) := by
  have pass (i : ℕ) := r.pass (r.h^[i] a) (by
    rw [← iterate_succ_apply' r.h i a]
    exact miss _)
  have pair (i : ℕ) : r.p (r.h^[i] a) = r.p a ∧ r.q (r.h^[i] a) = r.q a := by
    induction i with
    | zero => exact ⟨rfl,rfl⟩
    | succ i ih =>
      rw [iterate_succ_apply']
      exact ⟨(pass i).1.trans ih.1, (pass i).2.1.trans ih.2⟩
  have cell (i : ℕ) :
      r.p a * r.D (r.h^[i] a) - r.q a * r.D (r.h^[i] (r.v a)) =
        r.A (r.h^[i+1] a) - r.A (r.h^[i] a) := by
    have m := (miss.shift i).other r.hi r.vi r.comm r.fixX
      r.horiz r.vert (fun z nz => neg_ne_zero.mpr nz)
    have e := r.carry _ (m 1)
    rw [(pair i).1, (pair i).2, (pass i).2.2] at e
    rw [iterate_succ_apply', r.comm.iterate_left i a]
    exact e
  have eq : r.p a * r.row w a - r.q a * r.row w (r.v a) = 0 := by
    unfold row
    rw [mul_sum, mul_sum, ← sum_sub_distrib, sum_congr rfl (fun i _ => cell i)]
    have e := sum_range_sub (fun i => r.A (r.h^[i] a)) w
    rw [e, ret]
    exact sub_self _
  rcases r.pair a with ⟨h,k⟩ | ⟨h,k⟩ <;> rw [h,k] at eq <;> omega

theorem horizontalCut (x : C) : ∃ i : ℕ, r.X (r.h^[i] x) := by
  by_contra bad
  have miss : Miss r.h r.X x := fun i h => bad ⟨i, h⟩
  obtain ⟨w, hw, hor⟩ := r.hi.mem_periodicPts x
  obtain ⟨u, hu, ver⟩ := r.vi.mem_periodicPts x
  apply noLoop (fun j => r.row w (r.v^[j] x)) (r.rowPositive w hw x) _ u hu
  · exact congrArg (r.row w) (show r.v^[u] x = x from ver)
  · intro j
    dsimp only
    rw [iterate_succ_apply']
    apply r.rowStep _ (miss.across r.comm r.fixX j)
    rw [r.comm.iterate_iterate w j x, show r.h^[w] x = x from hor]

theorem verticalCut (x : C) : ∃ i : ℕ, r.Y (r.v^[i] x) := by
  by_contra bad
  have miss : Miss r.v r.Y x := fun i h => bad ⟨i, h⟩
  have m := miss.other r.vi r.hi r.comm.symm r.fixY
    r.vert r.horiz (fun _ nz => neg_ne_zero.mp nz)
  obtain ⟨i, hi⟩ := r.horizontalCut x
  exact m i hi

lemma predecessor (inj : Injective f) (x : C) (i : ℕ) :
    ∃ a, f^[a] (f^[i] x) = x := by
  obtain ⟨n, hn, ret⟩ := inj.mem_periodicPts x
  refine ⟨i*n-i, ?_⟩
  rw [← iterate_add_apply, Nat.sub_add_cancel (Nat.le_mul_of_pos_right i hn)]
  exact ret.const_mul i

/-- This supplies marked predecessors for the grid argument and a joint
    mark as soon as a single checked cell exists. -/
theorem fromCorner (x : C) :
    ∃ z i j, r.X z ∧ r.Y z ∧ r.h^[i] (r.v^[j] z) = x := by
  obtain ⟨a, hx⟩ := r.horizontalCut x
  obtain ⟨b, hy⟩ := r.verticalCut (r.h^[a] x)
  obtain ⟨i, hi⟩ := predecessor r.hi x a
  obtain ⟨j, hj⟩ := predecessor r.vi (r.h^[a] x) b
  exact ⟨_, i, j, (along r.fixX _ b).mpr hx, hy, (congrArg (r.h^[i]) hj).trans hi⟩

#print axioms horizontalCut
#print axioms verticalCut
#print axioms fromCorner
end Fields
end CornerCheck
