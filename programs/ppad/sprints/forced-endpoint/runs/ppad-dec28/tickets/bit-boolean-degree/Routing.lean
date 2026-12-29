import Std

/- Extend each physical word by zero. Bits here are zero-based, so the copy
   in position i comes from the next allowed positive length at least i+1,
   minus one. We exclude the sentinel length n by the last address bit. -/
namespace EndpointDegree

abbrev Word := Nat → Bool

def unary (t : Nat) : Word := fun i => decide (i < t)

def copy (r : Nat → Nat) (x : Word) : Word :=
  fun i => x (r (i + 1) - 1)

def send (x z : Word) : Word :=
  fun i => x (i + 1) && !z i

def receive (y w : Word) : Word :=
  fun i => y i || w i

theorem guard (x y z : Bool) :
    (x || (y && !z)) = z ↔ (x = false → y = false) ∧ z = x := by
  cases x <;> cases y <;> cases z <;> decide

theorem normal (x z : Word) :
    receive x (send x z) = z ↔
    (∀ i, x i = false → x (i+1) = false) ∧ z = x := by
  constructor
  · intro h
    have hg := fun i => (guard (x i) (x (i+1)) (z i)).mp (congrFun h i)
    exact ⟨fun i => (hg i).1, funext fun i => (hg i).2⟩
  · rintro ⟨h, rfl⟩
    funext i
    exact (guard _ _ _).mpr ⟨h i, rfl⟩

theorem isUnary (x : Word) (n : Nat) (hn : 0 < n)
    (last : x (n-1) = false)
    (fall : ∀ i, x i = false → x (i+1) = false) :
    ∃ t < n, x = unary t := by
  have stay (i k : Nat) (hi : i ≤ k) (f : x i = false) : x k = false := by
    obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le hi
    induction d with
    | zero => exact f
    | succ d ih => exact fall _ (ih (by omega))
  have first : ∀ j, x j = false → ∃ t ≤ j, x t = false ∧ ∀ i < t, x i = true := by
    intro j
    induction j with
    | zero => exact fun h => ⟨0, Nat.le_refl _, h, fun _ hlt => by omega⟩
    | succ j ih =>
      intro h
      cases e : x j with
      | false =>
        obtain ⟨t, le, hit, early⟩ := ih e
        exact ⟨t, by omega, hit, early⟩
      | true =>
        refine ⟨j+1, Nat.le_refl _, h, ?_⟩
        intro i lt
        cases hxi : x i with
        | true => rfl
        | false => exact Bool.noConfusion (e.symm.trans (stay i j (by omega) hxi))
  obtain ⟨t, bound, hit, early⟩ := first (n-1) last
  refine ⟨t, by omega, ?_⟩
  funext i
  by_cases h : i < t
  · simp [unary, h, early i h]
  · simp [unary, h, stay t i (by omega) hit]

theorem copied (r : Nat → Nat) (zero : r 0 = 0)
    (up : ∀ i, i ≤ r i) (mono : ∀ i j, i ≤ j → r i ≤ r j) (t : Nat) :
    copy r (unary t) = unary t ↔ r t = t := by
  constructor
  · intro h
    cases t with
    | zero => exact zero
    | succ i =>
      have e := congrFun h i
      simp [copy, unary] at e
      have := up (i+1)
      omega
  · intro ht
    funext i
    by_cases h : i < t
    · have := mono (i+1) t h
      simp [copy, unary, h, show r (i+1) - 1 < t by omega]
    · have := up (i+1)
      simp [copy, unary, h, show ¬ r (i+1) - 1 < t by omega]

-- The two words at an active tail are the same prefix of an allowed length.
-- The guards at its head are all zero, independently of the chosen tail.
theorem active (r : Nat → Nat) (zero : r 0 = 0)
    (up : ∀ i, i ≤ r i) (mono : ∀ i j, i ≤ j → r i ≤ r j)
    (x z : Word) (n : Nat) (hn : 0 < n) :
    x (n-1) = false ∧ copy r x = x ∧ receive (copy r x) (send x z) = z ↔
    ∃ t < n, r t = t ∧ x = unary t ∧ z = unary t ∧ send x z = fun _ => false := by
  constructor
  · rintro ⟨last, same, hz⟩
    rw [same, normal] at hz
    obtain ⟨fall, hzEq⟩ := hz
    subst z
    obtain ⟨t, lt, rfl⟩ := isUnary x n hn last fall
    refine ⟨t, lt, (copied r zero up mono t).mp same, rfl, rfl, ?_⟩
    funext i
    by_cases h : i < t
    · simp [send, unary, h]
    · simp [send, unary, show ¬i+1 < t by omega]
  · rintro ⟨t, lt, ht, rfl, rfl, _⟩
    have eq := (copied r zero up mono t).mpr ht
    refine ⟨by simp [unary, show ¬ n-1 < t by omega], eq, ?_⟩
    rw [eq, normal]
    refine ⟨?_, rfl⟩
    intro i
    simp only [unary, decide_eq_false_iff_not]
    omega

#print axioms guard
#print axioms normal
#print axioms isUnary
#print axioms copied
#print axioms active
end EndpointDegree
