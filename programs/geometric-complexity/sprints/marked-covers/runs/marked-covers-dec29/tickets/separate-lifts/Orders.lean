import Std

/- The index type can include both mark and sheet. For the application s only
   permutes sheets within each mark. For an involution P = Pᵀ and k = 2q. -/
namespace SeparateLifts

variable {I : Type} {s : I → I}

def col (k : Int) (s : I → I) (x : I → Int) (i : I) : Int :=
  x i + k * (x i - x (s i))

def bounds (k : Int) (s : I → I) (y : I → Int) : Prop :=
  ∃ x : I → Int, ∀ i, y i = col k s x i

/-- Exact integer image, simultaneously on every orbit, including fixed points. -/
theorem image (hs : ∀ i, s (s i) = i) (k : Int) (y : I → Int) :
    bounds k s y ↔ ∀ i, 1 + 2*k ∣ y i - y (s i) := by
  constructor
  · rintro ⟨x, hx⟩ i
    refine ⟨x i - x (s i), ?_⟩
    rw [hx i, hx (s i)]
    unfold col
    rw [hs i, Int.add_mul, Int.one_mul, Int.mul_assoc, Int.mul_sub, Int.mul_sub]
    omega
  · intro h
    let t (i : I) := (y i - y (s i)) / (1 + 2*k)
    have ht (i : I) : (1 + 2*k) * t i = y i - y (s i) :=
      Int.mul_ediv_cancel' (h i)
    have flip (i : I) : t (s i) = - t i := by
      apply Int.eq_of_mul_eq_mul_left (show (1 : Int) + 2*k ≠ 0 by omega)
      rw [ht (s i), hs i, Int.mul_neg, ht i]
      omega
    let x (i : I) := y i - k * t i
    refine ⟨x, fun i => ?_⟩
    have diff : x i - x (s i) = t i := by
      unfold x
      rw [flip i, Int.mul_neg]
      have e := ht i
      rw [Int.add_mul, Int.one_mul, Int.mul_assoc] at e
      omega
    unfold col
    rw [diff]
    unfold x
    omega

def mark [DecidableEq I] (a : I) (m : Int) (i : I) : Int :=
  if i = a then m else 0

/-- All multiples that vanish in the cokernel. -/
theorem multiples [DecidableEq I] (hs : ∀ i, s (s i) = i)
    (k : Int) (a : I) (m : Int) :
    bounds k s (mark a m) ↔ s a = a ∨ 1 + 2*k ∣ m := by
  rw [image hs]
  constructor
  · intro h
    by_cases ha : s a = a
    · exact .inl ha
    · exact .inr (by simpa [mark, ha] using h a)
  · intro h i
    by_cases hi : i = a
    · subst i
      rcases h with ha | hm
      · simp [ha, Int.dvd_zero]
      · by_cases ha : s a = a
        · simp [ha, Int.dvd_zero]
        · simpa [mark, ha] using hm
    · by_cases hj : s i = a
      · have ne : s a ≠ a := by
          intro ha
          have eq := hs i
          rw [hj, ha] at eq
          exact hi eq.symm
        have hm := h.resolve_left ne
        simpa [mark, hi, hj, Int.zero_sub, Int.dvd_neg] using hm
      · simp [mark, hi, hj, Int.dvd_zero]

theorem order121 [DecidableEq I] (hs : ∀ i, s (s i) = i) (a : I)
    (ha : s a ≠ a) (m : Int) :
    bounds 60 s (mark a m) ↔ 121 ∣ m := by
  simpa [ha] using multiples hs 60 a m

/-- Image after reduction modulo 11, expressed without a field library. -/
theorem modEleven (hs : ∀ i, s (s i) = i) (y : I → Int) :
    (∃ x z : I → Int, ∀ i, y i = col 60 s x i + 11 * z i) ↔
    ∀ i, 11 ∣ y i - y (s i) := by
  constructor
  · rintro ⟨x, z, h⟩ i
    rw [h i, h (s i)]
    unfold col
    rw [hs i]
    refine ⟨11 * (x i - x (s i)) + (z i - z (s i)), ?_⟩
    omega
  · intro h
    refine ⟨y, fun i => -60 * ((y i - y (s i)) / 11), fun i => ?_⟩
    have e := Int.mul_ediv_cancel' (h i)
    simp only [col]
    omega

#print axioms image
#print axioms multiples
#print axioms order121
#print axioms modEleven

end SeparateLifts
