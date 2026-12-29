import Mathlib.Tactic
import Mathlib.Algebra.Group.Action.Pi
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

namespace Translate
open scoped Classical
variable {G X F W V : Type} [Group G] [Field F] [AddCommGroup W] [Module F W]
  [AddCommGroup V] [Module F V]

/-- Put a block at p(x) in the direct sum indexed by G.
    The functions used in the proof are linear in their vector inputs. -/
noncomputable def put (p : X → G) (J : X → V →ₗ[F] W) (v : X → V) (g : G) : W :=
  if h : ∃ x, p x = g then J h.choose (v h.choose) else 0

omit [Group G] in
lemma atLabel (p : X → G) (hp : Function.Injective p)
    (J : X → V →ₗ[F] W) (v : X → V) (x : X) :
    put p J v (p x) = J x (v x) := by
  have e : ∃ y, p y = p x := ⟨x, rfl⟩
  rw [put, dif_pos e, hp e.choose_spec]

noncomputable def embed (p : X → G) (J : X → V →ₗ[F] W) :
    (X → V) →ₗ[F] (G → W) where
  toFun := put p J
  map_add' := by
    intro v w
    funext g
    by_cases h : ∃ x, p x = g <;> simp [put, h]
  map_smul' := by
    intro c v
    funext g
    by_cases h : ∃ x, p x = g <;> simp [put, h]

def read (p : X → G) (C : X → W →ₗ[F] V) : (G → W) →ₗ[F] (X → V) where
  toFun f x := C x (f (p x))
  map_add' := by intros; funext x; simp
  map_smul' := by intros; funext x; simp

def shift (d : G) : (G → W) →ₗ[F] (G → W) where
  toFun f g := f (g * d)
  map_add' := by intros; rfl
  map_smul' := by intros; rfl

theorem regular (d e : G) (f : G → W) :
    shift (F := F) d (shift (F := F) e f) = shift (F := F) (d * e) f := by
  funext g
  change f (g * d * e) = f (g * (d * e))
  rw [mul_assoc]

theorem compress (p : X → G) (hp : Function.Injective p)
    (C : X → W →ₗ[F] V) (J : X → V →ₗ[F] W) (S : Set G)
    (diag : ∀ x v, C x (J x v) = v)
    (zero : ∀ x y, (p x)⁻¹ * p y ∈ S → ∀ v, C x (J y v) = 0) :
    (∀ v, read p C (embed p J v) = v) ∧
    ∀ d ∈ S, ∀ v, read p C (shift (F := F) d (embed p J v)) = 0 := by
  constructor
  · intro v
    funext x
    change C x (put p J v (p x)) = v x
    rw [atLabel p hp, diag]
  · intro d hd v
    funext x
    change C x (put p J v (p x * d)) = 0
    by_cases e : ∃ y, p y = p x * d
    · obtain ⟨y, hy⟩ := e
      rw [← hy, atLabel p hp]
      apply zero
      simpa [hy] using hd
    · rw [put, dif_neg e, map_zero]

theorem restrict (T : G → W →ₗ[F] W)
    (unit : ∀ w, T 1 w = w)
    (mul : ∀ g h w, T g (T h w) = T (g * h) w)
    (C : W →ₗ[F] V) (J : V →ₗ[F] W) (S : Set G)
    (diag : ∀ v, C (J v) = v)
    (zero : ∀ d ∈ S, ∀ v, C (T d (J v)) = 0) :
    (∀ g v, C (T g⁻¹ (T g (J v))) = v) ∧
    ∀ g h : G, g⁻¹ * h ∈ S → ∀ v, C (T g⁻¹ (T h (J v))) = 0 := by
  constructor
  · intro g v
    rw [mul, inv_mul_cancel, unit, diag]
  · intro g h hs v
    rw [mul, zero _ hs]

#print axioms regular
#print axioms compress
#print axioms restrict
end Translate
