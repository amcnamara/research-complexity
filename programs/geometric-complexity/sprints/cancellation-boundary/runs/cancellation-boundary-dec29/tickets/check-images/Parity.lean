import Mathlib.Algebra.Order.Ring.Int

/- Diagonal entries represent singles. Symmetric copies of an off-diagonal
   entry denote the same coordinate. A nonzero minor cannot use it twice. -/

namespace ImageCheck
variable {I : Type}
abbrev Word (I : Type) := I → Bool

def c (x : Word I) (ij : I × I) : Bool := x ij.1 && x ij.2

def mask (x y : Word I) (ij : I × I) := xor (c x ij) (c y ij)

theorem recover {x y u v : Word I} (hne : x ≠ y) (he : mask x y = mask u v) :
    (x = u ∧ y = v) ∨ (x = v ∧ y = u) := by
  obtain ⟨i,hi⟩ := Function.ne_iff.mp hne
  have diag (j : I) : xor (x j) (y j) = xor (u j) (v j) := by
    simpa [mask, c] using congrFun he (j,j)
  have atI := diag i
  have readBits (a b d f : Bool) (ne : a ≠ b) (h : xor a b = xor d f) :
      (∀ w z g l : Bool, xor w z = xor g l →
        xor (a && w) (b && z) = xor (d && g) (f && l) →
        if a = d then w = g ∧ z = l else w = l ∧ z = g) := by
    revert h ne
    cases a <;> cases b <;> cases d <;> cases f <;> decide
  have get (j : I) := readBits _ _ _ _ hi atI _ _ _ _ (diag j) (congrFun he (i,j))
  by_cases eq : x i = u i
  · have pair (j : I) : x j = u j ∧ y j = v j := by simpa [eq] using get j
    exact .inl ⟨funext (fun j => (pair j).1), funext (fun j => (pair j).2)⟩
  · have pair (j : I) : x j = v j ∧ y j = u j := by simpa [eq] using get j
    exact .inr ⟨funext (fun j => (pair j).1), funext (fun j => (pair j).2)⟩

def bit (b : Bool) : ℤ := if b then 1 else 0

def alt (x y u v : Word I) (ij : I × I) : ℤ :=
  bit (c x ij) - bit (c y ij) - bit (c u ij) + bit (c v ij)

theorem altMod (x y u v : Word I) (ij : I × I) :
    alt x y u v ij % 2 = bit (xor (mask x y ij) (mask u v ij)) := by
  unfold alt mask
  cases c x ij <;> cases c y ij <;> cases c u ij <;> cases c v ij <;> decide

theorem altRange (x y u v : Word I) (ij : I × I) : |alt x y u v ij| ≤ 2 := by
  unfold alt
  cases c x ij <;> cases c y ij <;> cases c u ij <;> cases c v ij <;> decide

theorem odd {K : Type} {a b c : K → Bool} {u v : K → ℤ}
    (ab : a ≠ b) (ac : a ≠ c) (bc : b ≠ c)
    (hu : ∀ i, u i % 2 = bit (xor (b i) (a i)))
    (hv : ∀ i, v i % 2 = bit (xor (c i) (a i))) :
    ∃ i j, (u i * v j - u j * v i) % 2 = 1 := by
  obtain ⟨i,hi⟩ := Function.ne_iff.mp ab
  have calcDet (j : K) : (u i * v j - u j * v i) % 2 =
      (bit (xor (b i) (a i)) * bit (xor (c j) (a j)) -
       bit (xor (b j) (a j)) * bit (xor (c i) (a i))) % 2 := by
    rw [Int.sub_emod, Int.mul_emod, Int.mul_emod (u j), hu, hv, hu, hv,
      ← Int.sub_emod]
  by_cases eq : a i = c i
  · obtain ⟨j,hj⟩ := Function.ne_iff.mp ac
    refine ⟨i,j,?_⟩
    rw [calcDet]
    have one {x y : Bool} (h : x ≠ y) : bit (xor y x) = 1 := by
      cases x <;> cases y <;> first | contradiction | decide
    rw [one hi, one hj, ← eq]
    simp [bit]
  · obtain ⟨j,hj⟩ := Function.ne_iff.mp bc
    refine ⟨i,j,?_⟩
    rw [calcDet]
    have one {x y : Bool} (h : x ≠ y) : bit (xor y x) = 1 := by
      cases x <;> cases y <;> first | contradiction | decide
    rw [one hi, one eq, one_mul, mul_one]
    generalize b j = x, c j = y, a j = z at hj ⊢
    cases x <;> cases y <;> cases z <;> first | contradiction | decide

/-- Six distinct target words, viewed as three ordered pairs, give
    an odd minor on two output coordinates. -/
theorem minor (w : Fin 6 → Word I) (inj : Function.Injective w) :
    let u := alt (w 2) (w 3) (w 0) (w 1)
    let v := alt (w 4) (w 5) (w 0) (w 1)
    ∃ i j, (u i * v j - u j * v i) % 2 = 1 := by
  have diff (a b d f : Fin 6) (ab : a ≠ b) (ad : a ≠ d) (af : a ≠ f) :
      mask (w a) (w b) ≠ mask (w d) (w f) := by
    intro eq
    rcases recover (fun h => ab (inj h)) eq with h | h
    · exact ad (inj h.1)
    · exact af (inj h.1)
  exact odd (diff 0 1 2 3 (by decide) (by decide) (by decide))
    (diff 0 1 4 5 (by decide) (by decide) (by decide))
    (diff 2 3 4 5 (by decide) (by decide) (by decide))
    (altMod _ _ _ _) (altMod _ _ _ _)

#print axioms minor
#print axioms recover
#print axioms altMod
#print axioms altRange
#print axioms odd
end ImageCheck
