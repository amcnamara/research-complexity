import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Sum
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

namespace WindowPacking

/-- Each test site is reached by a permutation depending only on the shift
and the site index. Store a failed site, or the root and the endpoint.
The separation hypothesis is the application of the finite window argument. -/
theorem count {X V I : Type} [Fintype X] [Fintype V] [Fintype I]
    (visit : V → I → Equiv.Perm X) (bad : X → Prop) [Fintype {x // bad x}]
    (last : X → V → X)
    (separate : ∀ x a b, (∀ i, ¬ bad (visit a i x)) →
      (∀ i, ¬ bad (visit b i x)) → last x a = last x b → a = b) :
    Fintype.card X * Fintype.card V ≤ Fintype.card X * Fintype.card X +
      Fintype.card V * (Fintype.card I * Fintype.card {x // bad x}) := by
  classical
  let code : X × V → (X × X) ⊕ (V × I × {x // bad x}) :=
    fun p => if h : ∃ i, bad (visit p.2 i p.1) then
      .inr (p.2, h.choose, ⟨visit p.2 h.choose p.1, h.choose_spec⟩)
    else .inl (p.1, last p.1 p.2)
  have inj : Function.Injective code := by
    rintro ⟨x, a⟩ ⟨y, b⟩ eq
    simp only [code] at eq
    split at eq <;> split at eq
    · rename_i ha hb
      have hab := congrArg Prod.fst (Sum.inr.inj eq)
      change a = b at hab
      subst b
      have hi := congrArg (fun p => p.2.1) (Sum.inr.inj eq)
      have hv := congrArg (fun p => p.2.2.val) (Sum.inr.inj eq)
      change ha.choose = hb.choose at hi
      change visit a ha.choose x = visit a hb.choose y at hv
      rw [hi] at hv
      exact Prod.ext ((visit a hb.choose).injective hv) rfl
    · contradiction
    · contradiction
    · rename_i ha hb
      have hxy := congrArg Prod.fst (Sum.inl.inj eq)
      change x = y at hxy
      subst y
      exact Prod.ext rfl (separate x a b (not_exists.mp ha) (not_exists.mp hb)
        (congrArg Prod.snd (Sum.inl.inj eq)))
  simpa only [Fintype.card_prod, Fintype.card_sum] using
    Fintype.card_le_of_injective code inj

/-- Losing one layer of the shift cube suffices, even at a perfect power. -/
theorem layer (u m : ℕ) (upper : m ≤ u ^ 8) :
    m + (u+1)^7 ≤ (u+1)^8 := by
  calc
    _ ≤ (u+1)^7 * u + (u+1)^7 := by
      apply Nat.add_le_add_right
      apply le_trans upper
      rw [pow_succ u 7]
      exact Nat.mul_le_mul_right u (Nat.pow_le_pow_left (Nat.le_succ u) 7)
    _ = _ := by ring

theorem incompatible (m L f A : ℕ)
    (lower : m + L^7 ≤ L^8)
    (small : A * L^4 * f < m)
    (tally : m * L^8 ≤ m * m + L^8 * (A * L^3 * f)) : False := by
  have lp : 0 < L := by
    by_contra! h
    have e : L = 0 := by omega
    subst L
    simp at lower
    omega
  apply (not_lt_of_ge (le_trans (Nat.mul_le_mul_left m lower) tally))
  calc
    _ = m * m + (A * L^4 * f) * L^7 := by ring
    _ < m * m + m * L^7 := Nat.add_lt_add_left (Nat.mul_lt_mul_of_pos_right small
      (Nat.pow_pos lp)) _
    _ = _ := by ring

/-- All inactive bundles reached in one signed step cost a full block. -/
theorem reserve {m e B n b s : ℕ}
    (blocks : 2 * B * (m + e) ≤ n)
    (votes : b ≤ B * m) (threshold : n ≤ 2 * b + 2 * s)
    (floorBound : s^2 ≤ n) (mp : 0 < m) (wide : 8 ≤ B) :
    B * e^2 ≤ 4 * m := by
  have mn : 16 ≤ n := by
    calc
      _ = 2 * 8 * 1 := rfl
      _ ≤ 2 * B * (m + e) := by
        gcongr
        omega
      _ ≤ _ := blocks
  have hs : 4 * s ≤ n := by
    by_cases h : s < 4
    · omega
    exact le_trans (Nat.mul_le_mul_right s (by omega : 4 ≤ s))
      (by simpa only [pow_two] using floorBound)
  have be : B * e ≤ s := by
    rw [Nat.mul_add, Nat.mul_assoc, Nat.mul_assoc] at blocks
    omega
  apply Nat.le_of_mul_le_mul_left _ (by omega : 0 < B)
  calc
    _ = (B * e)^2 := by ring
    _ ≤ s^2 := Nat.pow_le_pow_left be 2
    _ ≤ n := floorBound
    _ ≤ 4 * (B * m) := by omega
    _ = _ := by ring

/-- The integral root has no exceptional small cases. -/
theorem rounding {u m : ℕ} (mp : 0 < m) (least : (u-1)^8 < m) :
    (u+1)^8 ≤ 3^8 * m := by
  by_cases h : u ≤ 1
  · calc
      _ ≤ 3^8 := Nat.pow_le_pow_left (by omega) 8
      _ ≤ _ := Nat.le_mul_of_pos_right _ mp
  calc
    _ ≤ (3 * (u-1))^8 := Nat.pow_le_pow_left (by omega) 8
    _ = 3^8 * (u-1)^8 := mul_pow _ _ _
    _ ≤ _ := Nat.mul_le_mul_left _ least.le

theorem fits {m L f e B A P : ℕ} (mp : 0 < m)
    (upper : L^8 ≤ 3^8 * m) (loss : B * e^2 ≤ 4 * m)
    (errors : f ≤ P * e) (wide : 4 * 3^8 * (A*P)^2 < B) :
    A * L^4 * f < m := by
  by_contra! h
  apply lt_irrefl (B * m^2)
  calc
    _ ≤ B * (A * L^4 * f)^2 := by gcongr
    _ ≤ B * (A * L^4 * (P*e))^2 := by gcongr
    _ = (A*P)^2 * L^8 * (B * e^2) := by ring
    _ ≤ (A*P)^2 * (3^8 * m) * (4*m) := by gcongr
    _ = 4 * 3^8 * (A*P)^2 * m^2 := by ring
    _ < _ := Nat.mul_lt_mul_of_pos_right wide (Nat.pow_pos mp)

/-- For the indicated sizes there must be a collision of two different clean
shifts from the same root. The geometry proves that this entails acceptance. -/
theorem collision {X V I : Type} [Fintype X] [Fintype V] [Fintype I]
    (visit : V → I → Equiv.Perm X) (bad : X → Prop) [Fintype {x // bad x}]
    (last : X → V → X)
    {u m e B n b s A P : ℕ}
    (size : Fintype.card X = m) (mp : 0 < m)
    (upper : m ≤ u^8) (least : (u-1)^8 < m)
    (vectors : Fintype.card V = (u+1)^8) (sites : Fintype.card I = A * (u+1)^3)
    (blocks : 2 * B * (m + e) ≤ n) (votes : b ≤ B * m)
    (threshold : n ≤ 2 * b + 2 * s) (floorBound : s^2 ≤ n)
    (wide : 8 ≤ B) (margin : 4 * 3^8 * (A*P)^2 < B)
    (errors : Fintype.card {x // bad x} ≤ P * e) :
    ∃ x a b, (∀ i, ¬ bad (visit a i x)) ∧ (∀ i, ¬ bad (visit b i x)) ∧
       last x a = last x b ∧ a ≠ b := by
  by_contra no
  have tally := count visit bad last (fun x a b ha hb eq => by
    by_contra ne
    exact no ⟨x, a, b, ha, hb, eq, ne⟩)
  rw [size, vectors, sites] at tally
  exact incompatible _ _ _ _ (layer u m upper)
    (fits mp (rounding mp least) (reserve blocks votes threshold floorBound mp wide)
      errors margin) tally

/-- The period descent needs room for both the boundary margin and the
incomplete blocks lost on either side. -/
theorem zoom {h k a t j q : ℕ}
    (scale : 2 ≤ a) (period : t = a * q) (positive : 0 < t)
    (room : 2*k*t ≤ h+k) (crop : h ≤ a*j+k) :
    0 < q ∧ q < t ∧ 2*k*q ≤ j+k := by
  have m : 2*q ≤ t := by rw [period]; exact Nat.mul_le_mul_right q scale
  have qp : 0 < q := by
    by_contra! hz
    have q0 : q = 0 := by omega
    rw [q0, mul_zero] at period
    omega
  refine ⟨qp, by omega, ?_⟩
  apply Nat.le_of_mul_le_mul_left _ (by omega : 0 < a)
  calc
    _ = 2*k*t := by rw [period]; ring
    _ ≤ h+k := room
    _ ≤ a*j+2*k := by omega
    _ ≤ a*j+a*k := Nat.add_le_add_left (Nat.mul_le_mul_right k scale) _
    _ = _ := (Nat.mul_add _ _ _).symm

#print axioms count
#print axioms layer
#print axioms incompatible
#print axioms reserve
#print axioms rounding
#print axioms fits
#print axioms collision
#print axioms zoom
end WindowPacking
