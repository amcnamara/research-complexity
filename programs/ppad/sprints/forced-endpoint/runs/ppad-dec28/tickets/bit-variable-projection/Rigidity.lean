import Std

namespace VariableProjection.Rigidity

-- Integer normalization of a weighted mixture in the equality test.
-- x = center interval, y and w = other intervals, b,c = the two
-- signed gradients, q = Q_12, z is the homogeneous term in L.
structure Price where
  x : Int
  y : Int
  w : Int
  b : Int
  c : Int
  q : Int
  z : Int

def good (a : Price) : Prop :=
  0 ≤ a.y ∧ 0 ≤ a.w ∧ a.y ≤ 2*a.q ∧ a.w ≤ 2*a.q ∧
  -a.x ≤ a.b ∧ a.b ≤ a.x ∧ -a.x ≤ a.c ∧ a.c ≤ a.x ∧
  0 ≤ a.z ∧ a.z ≤ a.x ∧
  a.x * (2*a.z) = a.x*a.x - a.b*a.c

def eightL (a : Price) :=
  2*(a.y+a.w) + max (a.y-a.w) (a.w-a.y) + 8*a.z + min a.z a.y

def total (f : Price → Int) : List Price → Int
  | [] => 0
  | a :: xs => f a + total f xs

-- A squared midpoint inequality has already yielded b² ≥ x².
theorem extreme (b x : Int) (lo : -x ≤ b) (hi : b ≤ x)
    (sq : x*x ≤ b*b) : b = x ∨ b = -x := by
  by_cases upper : b = x
  · exact Or.inl upper
  by_cases lower : b = -x
  · exact Or.inr lower
  have u : 0 < x-b := by omega
  have v : 0 < x+b := by omega
  have := Int.mul_pos u v
  rw [Int.sub_mul, Int.mul_add, Int.mul_add, Int.mul_comm b x] at this
  omega

theorem every (f g : Price → Int) (xs : List Price)
    (bound : ∀ a ∈ xs, f a ≤ g a) (eq : total f xs = total g xs) :
    ∀ a ∈ xs, f a = g a := by
  have sums (ys : List Price) (h : ∀ a ∈ ys, f a ≤ g a) :
      total f ys ≤ total g ys := by
    induction ys with
    | nil => simp [total]
    | cons a ys ih =>
      have first := h a (by simp)
      have tail := ih (by intro w hw; exact h w (by simp [hw]))
      rw [total, total]
      omega
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have first := bound a (by simp)
    have rest : ∀ w ∈ xs, f w ≤ g w := by intro w hw; exact bound w (by simp [hw])
    have tail := sums xs rest
    rw [total, total] at eq
    intro u hu
    rcases List.mem_cons.mp hu with rfl | h
    · omega
    · exact ih rest (by omega) u h

theorem negated (f : Price → Int) (xs : List Price) :
    total (fun a => -f a) xs = -total f xs := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    rw [total, total, ih]
    omega

theorem signed (f : Price → Int) (xs : List Price)
    (lim : ∀ a ∈ xs, -a.x ≤ f a ∧ f a ≤ a.x)
    (sq : total Price.x xs * total Price.x xs ≤ total f xs * total f xs) :
    (∀ a ∈ xs, f a = a.x) ∨ (∀ a ∈ xs, f a = -a.x) := by
  have bounds (ys : List Price) (h : ∀ a ∈ ys, -a.x ≤ f a ∧ f a ≤ a.x) :
      -total Price.x ys ≤ total f ys ∧ total f ys ≤ total Price.x ys := by
    induction ys with
    | nil => simp [total]
    | cons a ys ih =>
      have f1 := h a (by simp)
      have t := ih (by intro w hw; exact h w (by simp [hw]))
      rw [total, total]
      omega
  have b := bounds xs lim
  rcases extreme _ _ b.1 b.2 sq with h|h
  · exact Or.inl (every f Price.x xs (fun a ha => (lim a ha).2) h)
  · have eq := every (fun a => -a.x) f xs (fun a ha => (lim a ha).1)
        (by rw [negated Price.x]; exact h.symm)
    exact Or.inr (fun a ha => (eq a ha).symm)

theorem same (a : Price) (ok : good a) (par : a.b * a.c = a.x * a.x) :
    eightL a ≤ 8*a.q := by
  unfold good at ok
  obtain ⟨_, _, _, _, _, _, _, _, _, _, eq⟩ := ok
  rw [par, Int.sub_self] at eq
  have hz : a.z = 0 := by
    by_cases h : a.x = 0
    · omega
    have := Int.eq_of_mul_eq_mul_left h
      (show a.x * (2*a.z) = a.x * 0 by rw [eq, Int.mul_zero])
    omega
  unfold eightL
  omega

theorem sumSame (xs : List Price) (lim : ∀ a ∈ xs, good a)
    (sign : ∀ a ∈ xs, a.b * a.c = a.x * a.x) :
    total eightL xs ≤ 8*total Price.q xs := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    have first := same a (lim a (by simp)) (sign a (by simp))
    have tail := ih (by intro u h; exact lim u (by simp [h]))
                    (by intro u h; exact sign u (by simp [h]))
    rw [total, total]
    omega

theorem boundOpposite (xs : List Price) (lim : ∀ a ∈ xs, good a) :
    total eightL xs ≤ 8*total Price.x xs + 4*(total Price.y xs + total Price.w xs) := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    have first := lim a (by simp)
    unfold good at first
    have tail := ih (by intro u h; exact lim u (by simp [h]))
    rw [total, total, total, total]
    unfold eightL
    unfold eightL at tail
    omega

-- When the signs are opposite, the two geodesics extend through the
-- midpoint and the opposite-end price inequality is assumed explicitly.
theorem mixture (xs : List Price) (lim : ∀ a ∈ xs, good a)
    (s1 : total Price.x xs * total Price.x xs ≤ total Price.b xs * total Price.b xs)
    (s2 : total Price.x xs * total Price.x xs ≤ total Price.c xs * total Price.c xs)
    (opp : 0 < total Price.x xs → (∀ a ∈ xs, a.b = -a.c) →
      2*total Price.x xs + total Price.y xs + total Price.w xs ≤ 2*total Price.q xs) :
    total eightL xs ≤ 8*total Price.q xs := by
  have h1 := signed Price.b xs (by intro a h; have := lim a h; unfold good at this; omega) s1
  have h2 := signed Price.c xs (by intro a h; have := lim a h; unfold good at this; omega) s2
  have caseO (h : ∀ a ∈ xs, a.b = -a.c) : total eightL xs ≤ 8*total Price.q xs := by
    by_cases live : 0 < total Price.x xs
    · have t := boundOpposite xs lim
      have r := opp live h
      omega
    have nonneg (ys : List Price) (ok : ∀ a ∈ ys, good a) :
        0 ≤ total Price.x ys ∧ total (fun _ => 0) ys = 0 := by
      induction ys with
      | nil => simp [total]
      | cons a ys ih =>
        have hd := ok a (by simp)
        unfold good at hd
        have tl := ih (by intro v hv; exact ok v (by simp [hv]))
        rw [total, total]
        omega
    have := nonneg xs lim
    have each := every (fun _ => 0) Price.x xs
      (by intro a ha; change 0 ≤ a.x; have := lim a ha; unfold good at this; omega) (by omega)
    apply sumSame xs lim
    intro a ha
    have hh := lim a ha
    unfold good at hh
    have eq : 0 = a.x := each a ha
    rw [show a.b = 0 by omega, show a.x = 0 by omega]
    simp
  rcases h1 with l|l <;> rcases h2 with r|r
  · apply sumSame xs lim
    intro a h
    rw [l a h, r a h]
  · apply caseO
    intro a h
    rw [l a h, r a h]
    omega
  · apply caseO
    intro a h
    rw [l a h, r a h]
  · apply sumSame xs lim
    intro a h
    rw [l a h, r a h, Int.neg_mul, Int.mul_neg]
    omega

#print axioms mixture
end VariableProjection.Rigidity
