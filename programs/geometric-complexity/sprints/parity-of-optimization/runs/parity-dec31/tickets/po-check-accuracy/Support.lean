import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

/- The subtraction of supports is checked on transverse segments.
The finite arrangement and the interpretation of its jumps are
geometric hypotheses discharged in review.md. -/

namespace ApexReview

/-- At a genuine apex crossing the hinge loses one unit of jump.
Here d is the absolute transverse rate of the primitive direction,
and m is the lattice length read in the height coordinate. -/
theorem paidJump (m : ℤ) (d a b : ℝ) (pos : 0 < m) (rate : 0 ≤ d)
    (jump : b - a = (m : ℝ) * d - d) : a ≤ b := by
  have one : (1 : ℝ) ≤ (m : ℝ) := by exact_mod_cast (show 1 ≤ m by omega)
  linarith [mul_le_mul_of_nonneg_right one rate]

/-- L i and R i evaluate the i-th affine restriction at parameters
zero and one, even outside its active interval. -/
def Sweep (a b : ℝ) : Prop :=
  ∃ (n : ℕ) (L R : ℕ → ℝ), R 0 = a ∧ R n = b ∧
    ∀ i < n, ∃ t : ℝ, 0 ≤ t ∧ t ≤ 1 ∧
      (1-t)*L i + t*R i = (1-t)*L (i+1) + t*R (i+1) ∧
      R i - L i ≤ R (i+1) - L (i+1)

theorem endpoint {a b : ℝ} (s : Sweep a b) : a ≤ b := by
  obtain ⟨n,L,R,rfl,rfl,steps⟩ := s
  have bound (i : ℕ) (hi : i ≤ n) : R 0 ≤ R i := by
    induction i with
    | zero => exact le_rfl
    | succ i ih =>
      obtain ⟨t,_,ht,tie,rise⟩ := steps i hi
      have h := mul_le_mul_of_nonneg_left rise (sub_nonneg.mpr ht)
      exact (ih (by omega)).trans (by linarith)
  exact bound n le_rfl

/-- The tested endpoint may itself be a multiple contact. Only
arbitrarily close transverse tests are required. -/
def LimitTest (a b : ℝ) : Prop :=
  ∀ η : ℝ, 0 < η → ∃ x y : ℝ, Sweep x y ∧ a - x ≤ η ∧ y - b ≤ η

theorem endpoint_limit {a b : ℝ} (s : LimitTest a b) : a ≤ b := by
  by_contra! lt
  obtain ⟨x,y,sw,hx,hy⟩ := s ((a-b)/3) (by linarith)
  linarith [endpoint sw]

variable {E W : Type*} [AddCommGroup E]

def total (P C : Set E) : Set E := {z | ∃ p ∈ P, ∃ c ∈ C, p + c = z}
def cut (P C : Set E) (e : E) : Set E := {q | q ∈ P ∧ q + e ∈ total P C}

noncomputable def diff (v : W → E →+ ℝ) (p c : W → ℝ) (e : E) (w : W) :=
  p w + c w - max (c w) (v w e)

def closedBy (v : W → E →+ ℝ) (A : Set E) (h : W → ℝ) : Prop :=
  ∀ q, q ∈ A ↔ ∀ w, v w q ≤ h w

/-- The intersection is precisely the family of linear minorants.
No nonemptiness of the intersection is assumed. -/
theorem cut_test (P C : Set E) (e : E) (v : W → E →+ ℝ) (p c : W → ℝ)
    (hp : closedBy v P p) (hs : closedBy v (total P C) (p+c)) :
    closedBy v (cut P C e) (diff v p c e) := by
  intro q
  change (q ∈ P ∧ q+e ∈ total P C) ↔ _
  rw [hp q, hs (q+e)]
  simp only [diff, Pi.add_apply, map_add]
  constructor
  · rintro ⟨a,b⟩ w
    rcases le_total (c w) (v w e) with h | h
    · rw [max_eq_right h]
      linarith [b w]
    · rw [max_eq_left h]
      linarith [a w]
  · intro h
    constructor
    · intro w
      linarith [h w, le_max_left (c w) (v w e)]
    · intro w
      linarith [h w, le_max_right (c w) (v w e)]

/-- G is the collection of gradients on full-dimensional chambers.
Each chamber is tested against every price by a limiting sweep.
This proves attainment as well as the upper bound on the cut. -/
theorem exact_residual (P C G : Set E) (e : E) (v : W → E →+ ℝ) (p c : W → ℝ)
    (hp : closedBy v P p) (hs : closedBy v (total P C) (p+c))
    (tests : ∀ g ∈ G, ∀ w, LimitTest (v w g) (diff v p c e w))
    (covered : ∀ w, ∃ g ∈ G, v w g = diff v p c e w) (w : W) :
    (∀ q ∈ cut P C e, v w q + max (c w) (v w e) ≤ p w + c w) ∧
    ∃ q ∈ cut P C e, v w q + max (c w) (v w e) = p w + c w := by
  have h := cut_test P C e v p c hp hs
  constructor
  · intro q hq
    exact le_sub_iff_add_le.mp ((h q).mp hq w)
  · obtain ⟨g,hg,attains⟩ := covered w
    refine ⟨g, (h g).mpr (fun u => endpoint_limit (tests g hg u)), ?_⟩
    exact eq_sub_iff_add_eq.mp attains

/-- Even if the proposed remainder was an arbitrary compact convex
set, separation and its support identity identify it with the cut. -/
theorem forced_remainder (P C T : Set E) (e : E) (v : W → E →+ ℝ) (p c t : W → ℝ)
    (hp : closedBy v P p) (hs : closedBy v (total P C) (p+c))
    (ht : closedBy v T t)
    (sum_eq : ∀ w, t w + max (c w) (v w e) = p w + c w) :
    T = cut P C e := by
  have he : t = diff v p c e := funext fun w => eq_sub_iff_add_eq.mpr (sum_eq w)
  ext q
  rw [ht q, cut_test P C e v p c hp hs q, he]

/-- Face comparison on an apex wall, after dropping the base
singleton and fixing a point of the remainder face. -/
theorem face_obstruction (P : Set E) (e c t : E) (ne : e ≠ c)
    (lift : ∀ k, k = e ∨ k = c → ∃ p ∈ P, p + c = t + k) :
    ∃ x ∈ P, ∃ y ∈ P, x ≠ y := by
  obtain ⟨x,hx,u⟩ := lift e (Or.inl rfl)
  obtain ⟨y,hy,v⟩ := lift c (Or.inr rfl)
  refine ⟨x,hx,y,hy,?_⟩
  intro eq
  exact ne (add_left_cancel (u.symm.trans (by rw [eq,v])))

/-- In the accuracy argument t is the sole shift. At a coexposed
pair one of the two opposite displacements is inward. No rescaling
of the error set by the ambient dimension is performed. -/
theorem one_shift (P C K err : Set E) (e p c t : E)
    (base : C ⊆ K) (apex : e ∈ K) (hc : c ∈ C) (ht : t ∈ err)
    (zero : p-t ∈ P) (move : p-t+(c-e) ∈ P ∨ p-t+(e-c) ∈ P) :
    p+c ∈ total (total (cut P C e) K) err := by
  refine ⟨p-t+c, ?_, t, ht, by abel⟩
  rcases move with h | h
  · exact ⟨p-t+(c-e), ⟨h, p-t, zero, c, hc, by abel⟩, e, apex, by abel⟩
  · exact ⟨p-t, ⟨zero, p-t+(e-c), h, c, hc, by abel⟩, c, base hc, rfl⟩

#print axioms paidJump
#print axioms endpoint
#print axioms endpoint_limit
#print axioms cut_test
#print axioms exact_residual
#print axioms forced_remainder
#print axioms face_obstruction
#print axioms one_shift
end ApexReview
