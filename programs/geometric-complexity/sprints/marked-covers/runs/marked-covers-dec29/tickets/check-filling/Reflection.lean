import Mathlib.Tactic.Abel

/-!
Reflection of alternating prefix sums under the Fox update.
Space indices are 0,...,h. Time is staggered by one between neighboring
sites. Both boundaries are zero (empty prefix and total alternating sum).
-/
namespace PlatReflection

variable {A : Type} [AddCommGroup A] {h : ℕ}

def alt : ℕ → A → A
  | 0, x => x
  | n + 1, x => -alt n x

lemma alt_add (k : ℕ) (x y : A) : alt k (x+y) = alt k x + alt k y := by
  induction k with
  | zero => rfl
  | succ k ih => rw [alt, ih, alt, alt]; abel

lemma alt_neg (k : ℕ) (x : A) : alt k (-x) = -alt k x := by
  induction k with
  | zero => rfl
  | succ k ih => rw [alt, ih, alt]

lemma alt_comp (k l : ℕ) (x : A) : alt k (alt l x) = alt (l+k) x := by
  induction k with
  | zero => rfl
  | succ k ih => rw [alt, ih, ← Nat.add_assoc, alt]

lemma alt_even (b : ℕ) (x : A) : alt (2*b) x = x := by
  induction b with
  | zero => rfl
  | succ b ih => rw [Nat.mul_succ, alt, alt, neg_neg, ih]

structure Wave (h : ℕ) (A : Type) [AddCommGroup A] where
  u : ℕ → ℤ → A
  left : ∀ t, u 0 t = 0
  right : ∀ t, u h t = 0
  step : ∀ i t, i+2 ≤ h →
    u (i+1) (t+1) = u (i+1) (t-1) + u i t - u (i+2) t

namespace Wave
variable (w : Wave h A)

/-- The two differences travel in opposite directions. -/
def v (i : ℕ) (t : ℤ) := w.u (i+1) t - w.u i (t-1)
def z (i : ℕ) (t : ℤ) := w.u i t + w.u (i+1) (t-1)

lemma v_step (i : ℕ) (t : ℤ) (hi : i+2 ≤ h) :
    w.v i (t+1) = -w.v (i+1) t := by
  unfold v
  rw [w.step i t hi, add_sub_cancel_right]
  abel

lemma z_step (i : ℕ) (t : ℤ) (hi : i+2 ≤ h) :
    w.z (i+1) (t+1) = w.z i t := by
  unfold z
  rw [w.step i t hi, add_sub_cancel_right]
  abel

lemma v_travel (i k : ℕ) (t : ℤ) (hi : i+k < h) :
    w.v i (t+k) = alt k (w.v (i+k) t) := by
  induction k generalizing i with
  | zero => simp [alt]
  | succ k ih =>
    rw [Nat.cast_succ, ← add_assoc, w.v_step i _ (by omega),
      ih (i+1) (by omega), show i+1+k=i+(k+1) by omega, alt]

lemma z_travel (i k : ℕ) (t : ℤ) (hi : i+k < h) :
    w.z (i+k) (t+k) = w.z i t := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Nat.cast_succ, ← Nat.add_assoc, ← add_assoc t, w.z_step _ _ (by omega),
      ih (by omega)]

lemma bounce (i : ℕ) (t : ℤ) (hi : i < h) :
    w.v i (t+h) = alt (h-i) (w.z (h-1-i) t) := by
  let k := h-1-i
  have edge : i+k+1 = h := by omega
  have e : w.v (i+k) (t+i+1) = -w.z (i+k) (t+i) := by
    unfold v z
    rw [edge, w.right, w.right, add_sub_cancel_right]
    abel
  rw [show t+h=t+i+1+k by omega, w.v_travel i k _ (by omega), e,
    Nat.add_comm i k, w.z_travel k i t (by omega), alt_neg,
    show h-i=k+1 by omega, alt]

theorem reflect (i : ℕ) (t : ℤ) (hi : i ≤ h) :
    w.u i (t+h) = alt (h-i+1) (w.u (h-i) t) := by
  induction i generalizing t with
  | zero =>
    rw [w.left, Nat.sub_zero, w.right]
    rw [← sub_self (0 : A), sub_eq_add_neg, alt_add, alt_neg, add_neg_cancel, add_neg_cancel]
  | succ i ih =>
    have hit := w.bounce i t hi
    unfold v z at hit
    rw [show t+h-1=t-1+h by omega, ih (t-1) (by omega),
        show h-1-i=h-(i+1) by omega, show h-(i+1)+1=h-i by omega, alt, alt_add] at hit
    rw [show h-(i+1)+1=h-i by omega]
    exact add_right_cancel (by simpa only [sub_neg_eq_add] using hit)

end Wave

-- Each half starts with one of the two parities. On the active parity read
-- time 0 at entry and h at exit, on the other read 1 and h+1.
def offset (p i : ℕ) : ℤ := if i % 2 = p then 0 else 1

theorem half (b p : ℕ) (w : Wave (2*b) A) (i : ℕ) (hi : i ≤ 2*b) :
    w.u i (offset p i + ↑(2*b)) =
      alt (2*b-i+1) (w.u (2*b-i) (offset p (2*b-i))) := by
  rw [w.reflect i _ hi]
  unfold offset
  rw [show (2*b-i)%2 = i%2 by omega]

theorem center (b : ℕ) (first second : Wave (2*b) A)
    (seam : ∀ i, i ≤ 2*b →
      second.u i (offset 1 i) = first.u i (offset 0 i + ↑(2*b)))
    (i : ℕ) (hi : i ≤ 2*b) :
    second.u i (offset 1 i + ↑(2*b)) = first.u i (offset 0 i) := by
  rw [half b 1 second i hi, seam _ (by omega), half b 0 first _ (by omega),
    show 2*b-(2*b-i) = i by omega, alt_comp,
    show i+1+(2*b-i+1) = 2*(b+1) by omega, alt_even]

#print axioms Wave.reflect
#print axioms center
end PlatReflection
