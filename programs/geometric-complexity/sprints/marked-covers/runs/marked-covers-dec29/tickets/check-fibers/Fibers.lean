import Mathlib.Tactic.Group
import Mathlib.SetTheory.Cardinal.Finite
import Mathlib.GroupTheory.GroupAction.Basic
import Mathlib.Algebra.Group.Action.Pi
import Mathlib.Algebra.Group.Action.Prod

/-! Closed braid colors on the nonconstant branch and the diagonal orbit count. -/
namespace MarkedFibers

variable {G : Type} [Group G]

def byConj (h x : G) := h⁻¹ * x * h

def turn (t : G × G × G) : G × G × G :=
  (byConj t.1 t.2.1, byConj t.1 t.2.2, t.1)

def five (t : G × G × G) := turn (turn (turn (turn (turn t))))

def q (a b c : G) := c * b * a

def u (a b c : G) := b * a * q a b c

theorem five_turns (a b c : G) :
    five (a,b,c) = (byConj (u a b c) c, byConj (u a b c) a, byConj (u a b c) b) := by
  refine Prod.ext ?_ (Prod.ext ?_ ?_) <;> dsimp [five, turn, byConj, u, q] <;> group

-- Follow one strand. If x is the overstrand, its correction is the identity.
def walk : ℕ → G × G × G → G → G
  | 0, _, _ => 1
  | n + 1, t, x => x⁻¹ * t.1 * walk n (turn t) (byConj t.1 x)

def overWord : ℕ → G × G × G → G
  | 0, _ => 1
  | n + 1, t => t.1 * overWord n (turn t)

lemma walk_eq (n : ℕ) (t : G × G × G) (x : G) :
    walk n t x = (x⁻¹)^n * overWord n t := by
  induction n generalizing t x with
  | zero => simp [walk, overWord]
  | succ n ih =>
    have swap : SemiconjBy t.1 (byConj t.1 x)⁻¹ x⁻¹ := by
      unfold SemiconjBy byConj
      group
    rw [walk, ih, overWord, pow_succ', ← mul_assoc, mul_assoc _ t.1,
        (swap.pow_right n).eq]
    simp only [mul_assoc]

lemma over_triples (n : ℕ) (a b c : G) : overWord (3*n) (a,b,c) = q a b c ^ n := by
  induction n generalizing a b c with
  | zero => simp [overWord]
  | succ n ih =>
    have inv (x y z : G) : q (byConj x y) (byConj x z) x = q x y z := by
      unfold q byConj
      group
    rw [Nat.mul_succ, overWord, overWord, overWord]
    dsimp [turn]
    rw [ih, inv, inv, inv, pow_succ']
    unfold q byConj
    group

theorem longitude (a b c : G) : walk 15 (a,b,c) a = (a⁻¹)^15 * q a b c ^ 5 := by
  rw [walk_eq, show 15 = 3 * 5 by rfl, over_triples]

lemma collect (a t : G) :
    (t * a)^3 = t^3 * q a (byConj t a) (byConj t (byConj t a)) := by
  unfold q byConj
  simp only [pow_succ, pow_zero, one_mul]
  group

def Active (a : G) := {p : G × G //
  five (a, p.1, p.2) = (a, p.1, p.2) ∧ q a p.1 p.2 ^ 5 = 1}

def Roots (a : G) := {r : G // r^5 = 1 ∧ (r * a⁻¹)^3 = 1}

lemma extract {a b c : G} (fixed : five (a,b,c) = (a,b,c)) (hq : q a b c ^ 5 = 1) :
    u a b c = q a b c ^ 2 * a⁻¹ ∧ u a b c ^ 3 = 1 ∧
    byConj (u a b c) a = b ∧ byConj (u a b c) b = c := by
  rw [five_turns, Prod.mk.injEq, Prod.mk.injEq] at fixed
  obtain ⟨ha,hb,hc⟩ := fixed
  have hu : u a b c * a = q a b c ^ 2 := by
    calc
      _ = u a b c * byConj (u a b c) c := congrArg (u a b c * ·) ha.symm
      _ = c * u a b c := by simp [byConj, ← mul_assoc]
      _ = _ := by simp [u, q, sq, mul_assoc]
  refine ⟨by rw [← hu, mul_inv_cancel_right], ?_, hb, hc⟩
  apply mul_right_cancel (b := q a b c)
  calc
    _ = (u a b c * a)^3 := by rw [collect, hb, hc]
    _ = _ := by
      rw [hu, ← pow_mul, show 2 * 3 = 5 + 1 by rfl, pow_succ, hq]

lemma rebuild {a r : G} (hr : r^5 = 1) (ht : (r * a⁻¹)^3 = 1) :
    let t := r * a⁻¹
    let b := byConj t a
    let c := byConj t b
    five (a,b,c) = (a,b,c) ∧ q a b c = r^3 := by
  let t := r * a⁻¹
  let b := byConj t a
  let c := byConj t b
  have ta : t * a = r := inv_mul_cancel_right r a
  have t3 : t^3 = 1 := ht
  have hq : q a b c = r^3 := by
    have e := collect a t
    rw [ta, t3, one_mul] at e
    exact e.symm
  have close : byConj t c = a := by
    calc
      _ = byConj (t^3) a := by
        dsimp [b, c, byConj]
        simp only [pow_succ, pow_zero, one_mul]
        group
      _ = a := by simp [t3, byConj]
  have hu : u a b c = t := by
    apply mul_left_cancel (a := c)
    calc
      _ = q a b c ^ 2 := by simp [q, u, sq, mul_assoc]
      _ = r := by rw [hq, ← pow_mul, show 3 * 2 = 5 + 1 by rfl, pow_succ, hr, one_mul]
      _ = t * a := ta.symm
      _ = t * byConj t c := congrArg (t * ·) close.symm
      _ = _ := by simp [byConj, ← mul_assoc]
  change five (a,b,c) = (a,b,c) ∧ q a b c = r^3
  exact ⟨by rw [five_turns, hu, close], hq⟩

def braidEquiv (a : G) : Active a ≃ Roots a where
  toFun p := ⟨q a p.val.1 p.val.2 ^ 2, by
    obtain ⟨hu, h3, _⟩ := extract p.property.1 p.property.2
    exact ⟨by rw [← pow_mul, Nat.mul_comm, pow_mul, p.property.2, one_pow], hu ▸ h3⟩⟩
  invFun s :=
    let t := s.val * a⁻¹
    ⟨(byConj t a, byConj t (byConj t a)), by
      obtain ⟨fixed, hq⟩ := rebuild s.property.1 s.property.2
      refine ⟨fixed, ?_⟩
      dsimp [t]
      rw [hq, ← pow_mul, Nat.mul_comm, pow_mul, s.property.1, one_pow]⟩
  left_inv p := by
    obtain ⟨hu, _, hb, hc⟩ := extract p.property.1 p.property.2
    apply Subtype.ext
    dsimp
    rw [← hu, hb, hc]
  right_inv s := by
    obtain ⟨_, hq⟩ := rebuild s.property.1 s.property.2
    apply Subtype.ext
    dsimp
    rw [hq, ← pow_mul, show 3 * 2 = 5 + 1 by rfl, pow_succ, s.property.1, one_mul]

-- Fix a reference active coloring. Write each active choice as its unique
-- left-translation label. The first active position may be the padding.
def normalize {k : ℕ} (x : G × (Fin k → G)) : Fin k → G :=
  fun i => x.1⁻¹ * x.2 i

def orbitEquiv (G : Type) [Group G] (k : ℕ) :
    MulAction.orbitRel.Quotient G (G × (Fin k → G)) ≃ (Fin k → G) where
  toFun := Quotient.lift normalize (by
    intro x y h
    obtain ⟨g, rfl⟩ := MulAction.mem_orbit_iff.mp (MulAction.orbitRel_apply.mp h)
    funext i
    change (g * y.1)⁻¹ * (g * y.2 i) = y.1⁻¹ * y.2 i
    group)
  invFun f := Quotient.mk _ (1, f)
  left_inv := by
    refine Quotient.ind ?_
    intro x
    apply Quotient.sound
    apply MulAction.orbitRel_apply.mpr
    apply MulAction.mem_orbit_iff.mpr
    exact ⟨x.1⁻¹, Prod.ext (inv_mul_cancel _) rfl⟩
  right_inv f := by
    change normalize (1, f) = f
    funext i
    change (1 : G)⁻¹ * f i = f i
    simp

theorem fiber_card (H : Type) [Group H] (order : Nat.card H = 8) (k : ℕ) :
    Nat.card (MulAction.orbitRel.Quotient H (H × (Fin k → H))) = 8 ^ k := by
  rw [Nat.card_congr (orbitEquiv H k), Nat.card_fun, order,
    Nat.card_eq_fintype_card, Fintype.card_fin]

#print axioms longitude
#print axioms braidEquiv
#print axioms fiber_card

end MarkedFibers
