import Std

/- A point of a product grid supplies one signed weight for each tested word.
   The fibre condition is deliberately weaker than passing the colour demand.
   All integer weights may be simultaneously rescaled. -/
namespace TwoCopies

structure Factor where
  fibre : Bool
  correct : Bool
  w : Int
  off : fibre = false → w = 0
  onTarget : correct = true → 0 ≤ w

abbrev Point := List Factor

def weight : Point → Int
  | [] => 1
  | f :: fs => f.w * weight fs

def live (x : Point) := ∀ f ∈ x, f.fibre = true

def trueAt (x : Point) := ∀ f ∈ x, f.correct = true

def sound (x : Point) := live x → trueAt x

def large (a : Int) (x : Point) := ∀ f ∈ x, a ≤ f.w

theorem nonzero_live {x : Point} (h : weight x ≠ 0) : live x := by
  induction x with
  | nil => simp [live]
  | cons f fs ih =>
    have e : f.fibre = true := by
      cases he : f.fibre with
      | false => exact False.elim (h (by simp [weight, f.off he]))
      | true => rfl
    have t : weight fs ≠ 0 := fun hz => h (by simp [weight, hz])
    exact List.forall_mem_cons.mpr ⟨e, ih t⟩

theorem target_nonneg (x : Point) (ok : trueAt x) : 0 ≤ weight x := by
  induction x with
  | nil => decide
  | cons f fs ih =>
    have h := List.forall_mem_cons.mp ok
    exact Int.mul_nonneg (f.onTarget h.1) (ih h.2)

theorem sound_nonneg (x : Point) (ok : sound x) : 0 ≤ weight x := by
  by_cases hz : weight x = 0
  · omega
  exact target_nonneg x (ok (nonzero_live hz))

def power (a : Int) : Nat → Int
  | 0 => 1
  | n+1 => a * power a n

theorem large_weight (a : Int) (ha : 0 ≤ a) (x : Point) (h : large a x) :
    0 ≤ power a x.length ∧ power a x.length ≤ weight x := by
  induction x with
  | nil => simp [power, weight]
  | cons f fs ih =>
    have b := List.forall_mem_cons.mp h
    obtain ⟨nn, est⟩ := ih b.2
    refine ⟨Int.mul_nonneg ha nn, ?_⟩
    exact Int.le_trans (Int.mul_le_mul_of_nonneg_right b.1 nn)
      (Int.mul_le_mul_of_nonneg_left est (Int.le_trans ha b.1))

/- A sound rectangle may include points with wrong colours outside the
   indicated fibres. No sign hypothesis is needed on competing colours. -/
def tally (chosen : Point → Bool) : List Point → Int
  | [] => 0
  | x :: xs => (if chosen x then 1 else 0) + tally chosen xs

def total : List Point → Int
  | [] => 0
  | x :: xs => weight x + total xs

theorem rectangle (a : Int) (ha : 0 ≤ a) (n : Nat) (chosen : Point → Bool)
    (xs : List Point) (ok : ∀ x ∈ xs, sound x)
    (hit : ∀ x ∈ xs, chosen x = true → x.length = n ∧ large a x) :
    power a n * tally chosen xs ≤ total xs := by
  induction xs with
  | nil => simp [tally, total]
  | cons x xs ih =>
    have ho := List.forall_mem_cons.mp ok
    have hh := List.forall_mem_cons.mp hit
    have lower := ih ho.2 hh.2
    rw [tally, total, Int.mul_add]
    apply Int.add_le_add _ lower
    cases hc : chosen x with
    | false => simpa using sound_nonneg x ho.1
    | true =>
      obtain ⟨hl, hw⟩ := hh.1 hc
      simpa [hl] using (large_weight a ha x hw).2

#print axioms rectangle
end TwoCopies
