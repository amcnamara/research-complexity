import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Module.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Abel

/- For two prices w0,w, the signs of the linear form d at w0 and
   at their crossing force the sign at w. No genericity at the crossing. -/
namespace VertexMoves

noncomputable section

theorem through {s a b : ℝ} (hs : 0 < s) (hs' : s ≤ 1)
    (ha : a ≤ 0) (h : 0 ≤ (1-s)*a+s*b) : 0 ≤ b := by
  have h₁ : (1-s)*a ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by linarith) ha
  exact nonneg_of_mul_nonneg_right (by linarith : 0 ≤ s*b) hs

/-- A low vertex p and the lower endpoint q of the unit segment at
    the crossing. Here a,b are the values of q-p. All letters after the
    two prices are evaluations at the second price. -/
theorem up {s a b p q e d c h : ℝ} (hs : 0 < s) (hs' : s ≤ 1)
    (ha : a ≤ 0) (hc : 0 ≤ (1-s)*a+s*b)
    (atEnd : b = q-p) (upper : q+e-d ≤ h) (base : d ≤ c) :
    p+e ≤ h+c := by
  have := through hs hs' ha hc
  linarith

/-- A high vertex p and the upper endpoint q+e-d. The coexposed c
    dominates d at the first price but is no larger at the crossing. -/
theorem down {s a b p q e d c h f : ℝ} (hs : 0 < s) (hs' : s ≤ 1)
    (ha : a ≤ 0) (hc : 0 ≤ (1-s)*a+s*b)
    (atEnd : b = q+e-d-p) (lower : q ≤ h)
    (initial : f ≤ 0) (cross : 0 ≤ (1-s)*f+s*(d-c)) :
    p-e+c ≤ h := by
  have := through hs hs' ha hc
  have dc := through hs hs' initial cross
  linarith

variable {E : Type} [AddCommGroup E]

def cut (P C : Set E) (e : E) : Set E :=
  {p | p ∈ P ∧ ∃ y ∈ P, ∃ d ∈ C, p+e = y+d}

/-- The two local moves suffice at a jointly exposed pair. -/
theorem split (P C K : Set E) (e p c : E)
    (base : C ⊆ K) (apex : e ∈ K) (hp : p ∈ P) (hc : c ∈ C)
    (moves : (∃ y ∈ P, ∃ d ∈ C, p+e = y+d) ∨ p-e+c ∈ P) :
    ∃ q ∈ cut P C e, ∃ k ∈ K, p+c = q+k := by
  rcases moves with h|h
  · exact ⟨p, ⟨hp,h⟩, c, base hc, rfl⟩
  · exact ⟨p-e+c, ⟨h,p,hp,c,hc,by abel⟩, e, apex, by abel⟩

/-- If each wire merges all incoming masses, the sum of direct demands
    times slope deviations equals the sum of the local charged changes.
    Repeated inputs use total mass on the ordered pair of wire labels. -/
theorem loads {I : Type} [Fintype I] [Module ℝ E]
    (direct load : I → ℝ) (pass : I → I → ℝ) (drift charge : I → E)
    (join : ∀ j, load j = direct j + ∑ i, pass i j)
    (localEq : ∀ i, load i • drift i = (∑ j, pass i j • drift j) + charge i) :
    ∑ i, direct i • drift i = ∑ i, charge i := by
  have left : ∑ i, load i • drift i =
      (∑ i, direct i • drift i) + ∑ j, ∑ i, pass i j • drift j := by
    simp only [join,add_smul,Finset.sum_smul,Finset.sum_add_distrib]
  have right : ∑ i, load i • drift i =
      (∑ i, ∑ j, pass i j • drift j) + ∑ i, charge i := by
    simp only [localEq,Finset.sum_add_distrib]
  rw [Finset.sum_comm (f := fun j i => pass i j • drift j)] at left
  have both := left.symm.trans right
  rw [add_comm (∑ i, direct i • drift i)] at both
  exact add_left_cancel both

/-- Enough positive readings give a live shift for every nonempty
    apex contact, even for arbitrarily large signed coordinates. -/
theorem maskLive (m f l : ℝ) (hm : 0 < m) (hf : l ≤ f)
    (hf' : m-4*l ≤ f) : m < 32*f-8*l := by
  linarith

theorem maskOff (w l : ℝ) (hl : 0 < l) (bound : w ≤ 4*l) :
    32*(0:ℝ)-8*l < 0 ∧ w+(32*0-8*l) < 0 := by
  constructor <;> linarith

/-- A large failure factor even though the direction belongs to the
    tangent cone. Membership of the proposed move implies the premise. -/
theorem short (h p e c m t : ℝ) (hm : 0 < m+1)
    (gap : h-p = 1) (gain : c-e = m+1) (feasible : p+t*(c-e) ≤ h) :
    t ≤ 1/(m+1) := by
  rw [le_div_iff₀ hm]
  rw [gain] at feasible
  linarith

def digits (b : ℤ) : List ℤ → ℤ
  | [] => 0
  | z :: xs => z + b * digits b xs

/-- Small signed digits cannot cancel at the chosen base. -/
theorem digitsZero (b : ℤ) (hb : 0 < b) (xs : List ℤ)
    (small : ∀ z ∈ xs, |z| < b) (hz : digits b xs = 0) :
    ∀ z ∈ xs, z = 0 := by
  induction xs with
  | nil => simp
  | cons a tail ih =>
    have ha := small a (by simp)
    rw [digits] at hz
    have rest : digits b tail = 0 := by
      by_contra hn
      have hn' : 1 ≤ |digits b tail| := by
        have hp := abs_pos.mpr hn
        omega
      have aux := mul_le_mul_of_nonneg_left hn' hb.le
      have eq : |b * digits b tail| = b * |digits b tail| := by rw [abs_mul,abs_of_pos hb]
      rw [mul_one, ← eq, show b * digits b tail = -a by linarith, abs_neg] at aux
      exact (not_le.mpr ha) aux
    rw [rest,mul_zero,add_zero] at hz
    intro z h
    rcases List.mem_cons.mp h with eq|mem
    · exact eq.trans hz
    · exact ih (fun x hx => small x (List.mem_cons_of_mem _ hx)) rest z mem

theorem safeShift (b u z : ℤ) (pos : 0 < b) (nz : u ≠ 0) (small : |z| < b) :
    (0 < u ∧ 0 < b*u+z) ∨ (u < 0 ∧ b*u+z < 0) := by
  have bounds := abs_lt.mp small
  rcases lt_or_gt_of_ne nz with h|h
  · right
    have hx := mul_le_mul_of_nonneg_left (show u ≤ -1 by omega) pos.le
    exact ⟨h, by linarith⟩
  · left
    have hx := mul_le_mul_of_nonneg_left (show 1 ≤ u by omega) pos.le
    exact ⟨h, by linarith⟩

#print axioms through
#print axioms up
#print axioms down
#print axioms split
#print axioms loads
#print axioms maskLive
#print axioms maskOff
#print axioms short
#print axioms digitsZero
#print axioms safeShift
end
end VertexMoves
