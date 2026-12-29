import Std

namespace FourPhysical

-- Values in the reverse-after-forward and forward-after-reverse caps.
theorem caps :
    ∀ a z x y : Bool,
      (((y && (a || !y)) = a) ↔ (a = false ∨ y = true)) ∧
      ((((x && z) || !x) = z) ↔ (x = true ∨ z = true)) ∧
      ((x ^^ z) ^^ x) = z := by decide

def stripe (t : Int) : Bool := decide (t % 4 = 1 ∨ t % 4 = 2)

theorem flipStripe (t : Int) : stripe t = !(stripe (t-2)) := by
  rw [Bool.eq_iff_iff]
  simp [stripe]
  omega

-- The initial normalized equations only need to be available to 3q.
structure Word (q : Int) where
  u : Int → Bool
  v : Int → Bool
  past : ∀ t, t ≤ 0 → u t = false ∧ v t = false
  link : ∀ t, 0 < t → t ≤ 3*q → u t = (v t ^^ v (t-2))
  start : ∀ t, 0 < t → t ≤ 3*q → v t = (u (t-q) || !v (t-2))

variable {q : Int} (w : Word q) (hq : 6 ≤ q) (oddBlock : q % 4 = 2)
include hq

theorem firstV : ∀ t, 0 < t → t ≤ q → w.v t = stripe t := by
  intro t ht le
  rw [w.start t ht (by omega), (w.past (t-q) (by omega)).1, Bool.false_or]
  by_cases pos : 0 < t-2
  · rw [firstV (t-2) pos (by omega), ← flipStripe]
  · rw [(w.past (t-2) (by omega)).2]
    simp [stripe]
    omega
termination_by t => t.toNat

theorem firstU (t : Int) (ht : 0 < t) (le : t ≤ q) : w.u t = true := by
  rw [w.link t ht (by omega), w.start t ht (by omega), (w.past (t-q) (by omega)).1]
  cases w.v (t-2) <;> rfl

theorem secondV (t : Int) (ht : q < t) (le : t ≤ 2*q) : w.v t = true := by
  rw [w.start t (by omega) (by omega), firstU w hq _ (by omega) (by omega)]
  rfl

include oddBlock

theorem middle (t : Int) (ht : q-1 ≤ t) (le : t ≤ 2*q) : w.v t = true := by
  by_cases h : q < t
  · exact secondV w hq t h le
  · rw [firstV w hq t (by omega) (by omega)]
    simp [stripe]
    omega

theorem secondU (t : Int) (ht : q < t) (le : t ≤ 2*q) : w.u t = false := by
  rw [w.link t (by omega) (by omega), middle w hq oddBlock _ (by omega) le,
      middle w hq oddBlock _ (by omega) (by omega)]
  rfl

theorem thirdV : ∀ t, 2*q < t → t ≤ 3*q → w.v t = !(stripe t) := by
  intro t ht le
  rw [w.start t (by omega) le, secondU w hq oddBlock (t-q) (by omega) (by omega),
      Bool.false_or]
  by_cases pos : 2*q < t-2
  · rw [thirdV (t-2) pos (by omega), ← flipStripe]
  · rw [middle w hq oddBlock (t-2) (by omega) (by omega)]
    simp [stripe]
    omega
termination_by t => t.toNat

theorem firstStop (s : Int) (hs : 0 ≤ s) (limit : s ≤ 3*q) :
    (w.u (s+1-q) = false ∨ w.v (s-1) = true) ↔ s < 3*q := by
  by_cases h : s < 3*q
  · simp only [h, iff_true]
    by_cases left : s+1 ≤ q
    · exact Or.inl (w.past _ (by omega)).1
    by_cases late : s+1 > 2*q
    · exact Or.inl (secondU w hq oddBlock _ (by omega) (by omega))
    exact Or.inr (middle w hq oddBlock _ (by omega) (by omega))
  · have e : s = 3*q := by omega
    have h1 : w.v (s-1) = false := by
      rw [thirdV w hq oddBlock _ (by omega) (by omega)]
      simp [stripe]
      omega
    have h2 : w.u (s+1-q) = true := by
      rw [w.link _ (by omega) (by omega), w.start _ (by omega) (by omega),
          secondU w hq oddBlock _ (by omega) (by omega)]
      cases w.v (s+1-q-2) <;> rfl
    simp [h1, h2, h]

#print axioms caps
#print axioms firstStop
end FourPhysical
