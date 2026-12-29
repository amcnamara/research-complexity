import Std

namespace VariableProjection.Charge

-- Denominators of rational prices cleared. For one center x, a sample w
-- holds the neighboring price y and the signed difference b at x.
structure Sample where
  y : Int
  b : Int

def good (x : Int) (w : Sample) : Prop := 0 ≤ w.y ∧ -x ≤ w.b ∧ w.b ≤ x

def total (f : Sample → Int) : List Sample → Int
  | [] => 0
  | w :: ws => f w + total f ws

def size (ws : List Sample) := total (fun _ => 1) ws

-- numerator = 2 x z
def numerator (x : Int) (u v : Sample) := x*x-u.b*v.b

theorem symmetric (x a b : Int) (hx : 0 ≤ x)
    (ha : -x ≤ a ∧ a ≤ x) (hb : -x ≤ b ∧ b ≤ x) :
    -(x*x) ≤ a*b ∧ a*b ≤ x*x := by
  have p : - (x*x) ≤ a*x ∧ a*x ≤ x*x := by
    have l := Int.mul_le_mul_of_nonneg_right ha.1 hx
    have h := Int.mul_le_mul_of_nonneg_right ha.2 hx
    rw [Int.neg_mul] at l
    omega
  by_cases pos : 0 ≤ a
  · have l := Int.mul_le_mul_of_nonneg_left hb.1 pos
    have h := Int.mul_le_mul_of_nonneg_left hb.2 pos
    rw [Int.mul_neg] at l
    omega
  · have l := Int.mul_le_mul_of_nonneg_left hb.1 (show 0 ≤ -a by omega)
    have h := Int.mul_le_mul_of_nonneg_left hb.2 (show 0 ≤ -a by omega)
    rw [Int.mul_neg, Int.neg_mul, Int.neg_mul] at l
    rw [Int.neg_mul, Int.neg_mul] at h
    omega

theorem min_term (x : Int) (u v : Sample) (hx : 0 ≤ x)
    (hu : good x u) (hv : good x v) :
    numerator x u v * min x u.y ≤ x * min (numerator x u v) (2*(x*u.y)) := by
  have rng := symmetric x u.b v.b hx hu.2 hv.2
  have lo : 0 ≤ numerator x u v := by unfold numerator; omega
  have hi : numerator x u v ≤ x*x+x*x := by unfold numerator; omega
  have l := Int.mul_le_mul_of_nonneg_left (show min x u.y ≤ x by omega) lo
  have h := Int.mul_le_mul hi (show min x u.y ≤ u.y by omega)
    (show 0 ≤ min x u.y by have := hu.1; omega) (by omega)
  rw [Int.mul_comm _ x] at l
  rw [Int.add_mul, Int.mul_assoc] at h
  by_cases cmp : numerator x u v ≤ 2*(x*u.y)
  · rw [show min (numerator x u v) (2*(x*u.y)) = numerator x u v by omega]
    exact l
  · rw [show min (numerator x u v) (2*(x*u.y)) = (x*u.y)+(x*u.y) by omega,
        Int.mul_add]
    exact h

theorem coefficient (x a m s t : Int) (hx : 0 ≤ x) (ha : -x ≤ a ∧ a ≤ x)
    (hm : 0 ≤ m ∧ m ≤ x) (hs : -t ≤ s ∧ s ≤ t) :
    a*s*m ≤ x*x*t := by
  have rng := symmetric x a m hx ha (by omega)
  have ht : 0 ≤ t := by omega
  rw [Int.mul_assoc, Int.mul_comm s, ← Int.mul_assoc]
  by_cases h : 0 ≤ a*m
  · exact Int.le_trans (Int.mul_le_mul_of_nonneg_left hs.2 h)
      (Int.mul_le_mul_of_nonneg_right rng.2 ht)
  · have lo := Int.mul_le_mul_of_nonneg_left hs.1 (show 0 ≤ -(a*m) by omega)
    have hi := Int.mul_le_mul_of_nonneg_right rng.1 ht
    rw [Int.mul_neg, Int.neg_mul, Int.neg_mul] at lo
    rw [Int.neg_mul] at hi
    omega

def block (x : Int) (u v : Sample) : Int := min (numerator x u v) (2*(x*u.y))

theorem row (x : Int) (u : Sample) (ws : List Sample) (hx : 0 ≤ x)
    (hu : good x u) (ok : ∀ v ∈ ws, good x v) :
    (size ws * (x*x) - u.b * total Sample.b ws) * min x u.y ≤
      x * total (block x u) ws := by
  induction ws with
  | nil => simp [size, total]
  | cons v vs ih =>
    have h := min_term x u v hx hu (ok v (by simp))
    have prev := ih (by intro w hw; exact ok w (by simp [hw]))
    have split : size (v::vs) = 1 + size vs := rfl
    rw [split, total, total, Int.add_mul, Int.one_mul, Int.mul_add, Int.mul_add]
    rw [show x*x + size vs * (x*x) - (u.b*v.b + u.b*total Sample.b vs) =
         numerator x u v + (size vs * (x*x) - u.b*total Sample.b vs) by
           unfold numerator; omega, Int.add_mul]
    unfold block at *
    omega

-- After division by x, 2x and the squared number of samples:
-- average min(z,y) ≥ (average min(x,y) - |average b|) / 2.
theorem average (x t : Int) (ws : List Sample) (hx : 0 ≤ x)
    (ok : ∀ v ∈ ws, good x v)
    (ht : -t ≤ total Sample.b ws ∧ total Sample.b ws ≤ t) :
    size ws * (x*x) * total (fun u => min x u.y) ws - size ws * (x*x*t)
      ≤ x * total (fun u => total (block x u) ws) ws := by
  suffices ∀ us : List Sample, (∀ u ∈ us, good x u) →
      size ws * (x*x) * total (fun u => min x u.y) us - size us * (x*x*t)
        ≤ x * total (fun u => total (block x u) ws) us from this ws ok
  intro us
  induction us with
  | nil => simp [total, size]
  | cons u us ih =>
    intro valid
    have hu := valid u (by simp)
    have step := row x u ws hx hu ok
    rw [Int.sub_mul] at step
    have dec := coefficient x u.b (min x u.y) (total Sample.b ws) t hx hu.2
        (by have := hu.1; omega) ht
    have prev := ih (by intro w hw; exact valid w (by simp [hw]))
    have split : size (u::us) = 1 + size us := rfl
    rw [split, total, total, Int.mul_add, Int.add_mul, Int.one_mul, Int.mul_add]
    omega

theorem cancel (a d x y : Int) :
    2*(a*x+(d-a)*y)+(d-2*a)*(x-y)=d*(x+y) := by
  rw [Int.sub_mul, Int.sub_mul, Int.mul_sub, Int.mul_sub,
      Int.mul_assoc 2 a x, Int.mul_assoc 2 a y, Int.mul_add d]
  omega

#print axioms average
#print axioms cancel
end VariableProjection.Charge
