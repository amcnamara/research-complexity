import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Logic.Equiv.Sum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! The two projections on patterns need not be independent. First refine
to the joint pattern, then switch the order of conditioning. -/
namespace Advice
open Finset
noncomputable section

def mean {X : Type*} [Fintype X] (f : X → ℚ) : ℚ :=
  (∑ x, f x) / (Fintype.card X : ℚ)

variable {X Y I : Type*}

/-- Every two fibers of the projection can be put in bijection. -/
def EqualFibers (p : X → Y) : Prop :=
  ∀ y z : Y, Nonempty ({x // p x = y} ≃ {x // p x = z})

/-- An involutory translation taking each specified fiber to the other
suffices. The involution need only be defined on the pattern type. -/
theorem equal_of_translate (p : X → Y)
    (move : ∀ i j, ∃ t : X → X, (∀ x, t (t x) = x) ∧
      (∀ x, p x = i → p (t x) = j) ∧ (∀ x, p x = j → p (t x) = i)) :
    EqualFibers p := by
  intro i j
  obtain ⟨t,inv,ij,ji⟩ := move i j
  exact ⟨⟨fun x => ⟨t x.val, ij _ x.property⟩, fun y => ⟨t y.val, ji _ y.property⟩,
    fun x => Subtype.ext (inv x.val), fun y => Subtype.ext (inv y.val)⟩⟩

/-- A surjective restriction from an affine space of bit words has
equal fibers. The same proof applies after any common pins. -/
theorem affine_restriction {E D : Type*} (V : (E → Bool) → Prop)
    (U : (D → Bool) → Prop) (idx : D → E)
    (closed : ∀ a b c, V a → V b → V c → V (fun e => (a e ^^ b e) ^^ c e))
    (p : Subtype V → Subtype U)
    (restrict : ∀ x i, (p x).val i = x.val (idx i)) (onto : Function.Surjective p) :
    EqualFibers p := by
  have undo : ∀ x a b : Bool, ((((x ^^ a) ^^ b) ^^ a) ^^ b) = x := by decide
  have first : ∀ x y : Bool, ((x ^^ x) ^^ y) = y := by decide
  have last : ∀ x y : Bool, ((y ^^ x) ^^ y) = x := by decide
  apply equal_of_translate
  intro i j
  obtain ⟨a,rfl⟩ := onto i
  obtain ⟨b,rfl⟩ := onto j
  let t : Subtype V → Subtype V := fun x =>
    ⟨_, closed _ _ _ x.property a.property b.property⟩
  refine ⟨t, ?_, ?_, ?_⟩
  · intro x
    exact Subtype.ext (funext fun e => undo (x.val e) (a.val e) (b.val e))
  · intro x h
    apply Subtype.ext
    funext e
    have eq := congrArg (fun y : Subtype U => y.val e) h
    simp only [restrict] at eq
    simp only [restrict,t,eq,first]
  · intro x h
    apply Subtype.ext
    funext e
    have eq := congrArg (fun y : Subtype U => y.val e) h
    simp only [restrict] at eq
    simp only [restrict,t,eq,last]

theorem disintegrate [Fintype X] [Fintype Y] [Nonempty Y] [DecidableEq Y]
    (p : X → Y) (flat : EqualFibers p) (f : X → ℚ) :
    mean f = mean (fun y => mean (fun x : {x // p x = y} => f x.val)) := by
  classical
  let y₀ := Classical.arbitrary Y
  let n := Fintype.card {x // p x = y₀}
  have size (y : Y) : Fintype.card {x // p x = y} = n :=
    Fintype.card_congr (flat y y₀).some
  have total : Fintype.card X = Fintype.card Y * n := by
    rw [← Fintype.card_congr (Equiv.sigmaFiberEquiv p), Fintype.card_sigma]
    simp [size]
  have group : (∑ x, f x) = ∑ y, ∑ x : {x // p x = y}, f x.val := by
    rw [← (Equiv.sigmaFiberEquiv p).sum_comp f, Fintype.sum_sigma]
    rfl
  simp only [mean,group,total,Nat.cast_mul,size,← Finset.sum_div]
  rw [div_mul_eq_div_div_swap]

theorem forget [Fintype X] [Fintype Y] (p : X → Y)
    (flat : EqualFibers p) (onto : Function.Surjective p) [Nonempty Y] (f : Y → ℚ) :
    mean (fun x => f (p x)) = mean f := by
  classical
  rw [disintegrate p flat]
  congr 1
  funext y
  obtain ⟨x,hx⟩ := onto y
  letI : Nonempty {x // p x = y} := ⟨⟨x,hx⟩⟩
  have nz : (Fintype.card {x // p x = y} : ℚ) ≠ 0 :=
    Nat.cast_ne_zero.mpr Fintype.card_ne_zero
  have same : (fun w : {x // p x = y} => f (p w.val)) = fun _ => f y :=
    funext fun w => congrArg f w.property
  rw [same]
  simp [mean, nz]

theorem interchange [Fintype I] [Fintype Y] (f : I → Y → ℚ) :
    mean (fun i => mean (f i)) = mean (fun y => mean (fun i => f i y)) := by
  simp only [mean,← Finset.sum_div]
  rw [Finset.sum_comm]
  ring

/-- With the tested flat positions and nonflat table choices fixed, i is
the remaining exterior choice. W i is the joint pattern, Z i the pattern
before refinement, Y the new virtual bits. Marginals of both projections
are uniform for *every* exterior choice. -/
theorem refine_law [Fintype I] [Fintype Y] [Nonempty Y] [DecidableEq Y]
    {W Z : I → Type*} [∀ i, Fintype (W i)] [∀ i, Fintype (Z i)] [∀ i, Nonempty (Z i)]
    (old : ∀ i, W i → Z i) (pin : ∀ i, W i → Y)
    (flatOld : ∀ i, EqualFibers (old i)) (ontoOld : ∀ i, Function.Surjective (old i))
    (flatPin : ∀ i, EqualFibers (pin i))
    (score : ∀ i, Z i → ℚ) :
    mean (fun i => mean (score i)) =
      mean (fun y => mean (fun i =>
        mean (fun w : {w // pin i w = y} => score i (old i w.val)))) := by
  rw [← interchange (fun i y => mean (fun w : {w // pin i w = y} => score i (old i w.val)))]
  congr 1
  funext i
  rw [← forget (old i) (flatOld i) (ontoOld i), disintegrate (pin i) (flatPin i)]


/-- A missing child boosts the conditional probability. All indices here
are children with positive mass. -/
theorem raise_density [Fintype I] (w p : I → ℚ) (hpos : ∀ i, 0 < w i)
    (sumOne : ∑ i, w i = 1) (a ε : ℚ) (ha : 0 < a) (he : ε < 1)
    (mix : ∑ i, w i * p i = a) (j : I) (heavy : ε ≤ w j) (absent : p j = 0) :
    ∃ i, a / (1 - ε) ≤ p i := by
  classical
  let rest := (univ : Finset I).erase j
  have wt : ∑ i ∈ rest, w i = 1 - w j := by
    rw [← sumOne, eq_sub_iff_add_eq]
    exact sum_erase_add _ _ (mem_univ j)
  have av : ∑ i ∈ rest, w i * p i = a := by
    have split := sum_erase_add univ (fun i => w i * p i) (mem_univ j)
    change (∑ i ∈ rest, w i * p i) + w j * p j = ∑ i, w i * p i at split
    rw [absent, mul_zero, add_zero, mix] at split
    exact split
  have ne : rest.Nonempty := by
    apply Classical.byContradiction
    intro bad
    rw [not_nonempty_iff_eq_empty.mp bad, sum_empty] at av
    exact ha.ne av
  have hd : 0 < 1 - ε := sub_pos.mpr he
  apply Classical.byContradiction
  intro fail
  have small (i : I) : p i < a / (1 - ε) := lt_of_not_ge fun h => fail ⟨i,h⟩
  have lt : ∑ i ∈ rest, w i * p i < ∑ i ∈ rest, w i * (a / (1 - ε)) :=
    sum_lt_sum_of_nonempty ne (fun i _ => mul_lt_mul_of_pos_left (small i) (hpos i))
  rw [av, ← sum_mul, wt] at lt
  have le := mul_le_mul_of_nonneg_right (sub_le_sub_left heavy (1 : ℚ))
    (div_pos ha hd).le
  rw [mul_div_cancel₀ _ hd.ne'] at le
  exact (not_lt_of_ge le) lt

#print axioms equal_of_translate
#print axioms affine_restriction
#print axioms disintegrate
#print axioms forget
#print axioms refine_law
#print axioms raise_density

end
end Advice
