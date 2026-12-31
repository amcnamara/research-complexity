import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- Algebra for the counterexample to counting first changes.
The signs, neighborhoods, and size of the supplied diagram are
handled separately in the proof note. -/
namespace FirstFlags

/-- A large coefficient protects an integral test even if slopes
are chosen independently on neighboring regions. -/
theorem protect (M x y : ℤ) (tiny : |y| < M) (zero : M*x+y=0) : x=0 ∧ y=0 := by
  have hm := lt_of_le_of_lt (abs_nonneg y) tiny
  obtain ⟨h₁,h₂⟩ := abs_lt.mp tiny
  have h : x=0 := by
    by_contra ne
    rcases lt_or_gt_of_ne ne with h | h
    · nlinarith [mul_le_mul_of_nonneg_left (show x ≤ -1 by omega) hm.le]
    · nlinarith [mul_le_mul_of_nonneg_left (show 1 ≤ x by omega) hm.le]
  exact ⟨h,by simpa [h] using zero⟩

def value (T : ℤ) : List ℤ → ℤ
  | [] => 0
  | a :: xs => a + T*value T xs

theorem digits (T : ℤ) (xs : List ℤ) (small : ∀ x ∈ xs, |x| < T)
    (zero : value T xs = 0) : ∀ x ∈ xs, x = 0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    rw [value,add_comm] at zero
    have p := protect T _ a (small _ (List.mem_cons_self ..)) zero
    intro x hx
    rcases List.mem_cons.mp hx with h | h
    · exact h.trans p.2
    · exact ih (fun z hz => small z (List.mem_cons_of_mem _ hz)) p.1 x h

/-- Think of xs as the evaluations of all tied rows against one
fixed test, and oddRow as the reading of the singled-out row. -/
theorem avoid (T oddRow : ℤ) (xs : List ℤ)
    (bound : |oddRow| < T) (small : ∀ x ∈ xs, |x| < T)
    (detected : ∃ x ∈ xs, x ≠ 0) :
    2*T*value T xs + oddRow ≠ 0 := by
  intro h
  have half := (protect T (2*value T xs) oddRow bound (by linarith)).1
  obtain ⟨x,hx,nz⟩ := detected
  exact nz (digits T xs small (by omega) x hx)

def cap (w x : ℚ) := max (-w) (min w x)

theorem keeps (w x : ℚ) (h : |x| < w) : cap w x = x := by
  obtain ⟨p,q⟩ := abs_lt.mp h
  unfold cap
  rw [min_eq_right q.le, max_eq_right p.le]

theorem rejects (w x y : ℚ) (hw : 0 ≤ w)
    (out : (w < x ∧ w < y) ∨ (x < -w ∧ y < -w)) :
    cap w x - cap w y = 0 := by
  unfold cap
  rcases out with ⟨a,b⟩ | ⟨a,b⟩
  · rw [min_eq_left a.le,min_eq_left b.le,sub_self]
  · rw [min_eq_right (by linarith : x ≤ w), min_eq_right (by linarith : y ≤ w),
        max_eq_left a.le, max_eq_left b.le, sub_self]

/-- The wide and narrow windows have a strict margin at the center. -/
theorem margins (R H d : ℚ) (p : 0 < R) (unit : 1 ≤ |d|) (bound : |d| ≤ H) :
    R < |2*R*d| ∧ |2*R*d| < (2*H+1)*R := by
  rw [abs_mul, abs_of_pos (show 0 < 2*R by positivity)]
  constructor <;> nlinarith

/-- Near a tight center, an admitted linear gap evaluated at the two
shifted prices gives exactly its change on the original argument. -/
theorem reading (w K h e : ℚ) (a : |K*h+e| < w) (b : |(K+1)*h+e| < w) :
    cap w ((K+1)*h+e) - cap w (K*h+e) = h := by
  rw [keeps w _ a, keeps w _ b]
  ring

/-- An even error cannot erase the selected odd coordinate. -/
theorem odd_coord (j b p q : ℤ) :
    ∃ m : ℤ, (2*p+1)*(2*j+(2*b+1))+2*q = 2*m+1 := by
  exact ⟨2*p*j+2*p*b+p+j+b+q,by ring⟩

theorem sides (M x e : ℚ) (small : |e| < M) (large : 1 ≤ |x|) :
    (0 < M*x+e ∧ 0 < x) ∨ (M*x+e < 0 ∧ x < 0) := by
  have pos := lt_of_le_of_lt (abs_nonneg e) small
  obtain ⟨p,q⟩ := abs_lt.mp small
  rcases le_abs.mp large with hp | hn
  · left; constructor <;> nlinarith
  · right; constructor <;> nlinarith

/-- Balancing degrees at a maximum preserves the exact comparison,
including open ties. No sign condition on the offset. -/
theorem common_offset (x y a b t c : ℤ) :
    max (x+a*t+(c-a)*t) (y+b*t+(c-b)*t) = max x y+c*t := by
  rw [show x+a*t+(c-a)*t=x+c*t by ring, show y+b*t+(c-b)*t=y+c*t by ring]
  exact max_add_add_right x y (c*t)

#print axioms protect
#print axioms avoid
#print axioms margins
#print axioms reading
#print axioms rejects
#print axioms odd_coord
#print axioms sides
#print axioms common_offset
end FirstFlags
