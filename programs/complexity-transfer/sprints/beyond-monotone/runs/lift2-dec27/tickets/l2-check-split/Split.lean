import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.Data.ZMod.Basic
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Nat.Log

namespace SplitReview

abbrev Bit := ZMod 2
abbrev Port := Fin 4
abbrev Tuple := Port → Bit

def dot (m x : Tuple) : Bit := ∑ j, m j * x j

/-- The score selector may include rank zero and the rank equal to the
    number of external incidences. The cap on D includes both endpoints. -/
theorem rounds (D v : ℕ) (big : 100000 ≤ v) (small : 10000 * D ≤ 9 * v) :
    Nat.clog 2 (D+1) + 14 ≤ Nat.clog 2 (16*v) ∧
    Nat.clog 2 ((D+4)/4) + 16 ≤ Nat.clog 2 (16*v) := by
  have room (b a : ℕ) (lo : 2^b ≤ 16*v) (hi : a * 2^b ≤ 16*v) :
      Nat.clog 2 a + b ≤ Nat.clog 2 (16*v) := by
    have hb := Nat.clog_mono_right 2 lo
    rw [Nat.clog_pow 2 b (by decide)] at hb
    have ht := hi.trans (Nat.le_pow_clog (b := 2) (by decide) (16*v))
    have split : 2 ^ Nat.clog 2 (16*v) =
        2 ^ (Nat.clog 2 (16*v) - b) * 2 ^ b := by
      rw [← Nat.pow_add, Nat.sub_add_cancel hb]
    rw [split] at ht
    have hle := Nat.le_of_mul_le_mul_right ht (Nat.pow_pos (by decide : 0 < 2))
    have := (Nat.le_pow_iff_clog_le (by decide : 1 < 2)).mp hle
    omega
  constructor <;> apply room <;> omega

/-- a counts the guest link incidences plus both partial runs per owner,
    c bounds core link incidences, k counts cycles, r counts all requests.
    One group of consecutive cycles can span 32 cycles. -/
theorem cut (D v a c k r : ℕ) (big : 1000000 ≤ v)
    (req : r ≤ 4*(v-r)) (rk : r ≤ v) (num : 3000*k ≤ r)
    (links : 1000*c ≤ r) (owners : 100000*a ≤ v)
    (boundary : D ≤ a+c+6*(k/32)+40) : 10000*D ≤ 9*v := by omega

/- Every enabled tuple is a separate coordinate of the consistency system. -/
variable {I V E : Type} [DecidableEq V]
def supported (owner : I → V) (v : V) (f : I → Bit) : I → Bit :=
  fun i => if owner i = v then f i else 0

def flag (owner : I → V) (v : V) := supported owner v (fun _ => 1)
def entry (owner : I → V) (x : I → Tuple) (v : V) (j : Port) :=
  supported owner v (fun i => x i j)

theorem bits : ∀ a b : Bit, a ≠ b → a + b = 1 := by decide
theorem cancel : ∀ a b : Bit, a + b = 0 → a = b := by decide
theorem nonzero : ∀ a : Bit, a ≠ 0 → a = 1 := by decide

/-- The annihilator of the Bob responses has value one on every vertex
    flag under constancy of the dual values on the flags. -/
theorem common [Fintype V] (owner : I → V) (charge : V → Bit)
    (f : Module.Dual Bit (I → Bit)) (outside : f (charge ∘ owner) ≠ 0)
    (constant : ∀ v w, f (flag owner v) = f (flag owner w)) :
    ∀ v, f (flag owner v) = 1 := by
  have split : charge ∘ owner = ∑ v, charge v • flag owner v := by
    funext i
    simp [Finset.sum_apply, flag, supported, Function.comp_def, mul_ite]
  intro v
  apply nonzero
  intro bad
  apply outside
  rw [split, map_sum]
  apply Finset.sum_eq_zero
  intro w _
  rw [map_smul, constant w v, bad, smul_zero]

/-- Every linear form on the projected address takes a value seen on
    this vertex. This also rules out empty rows. -/
theorem hit (owner : I → V) (x : I → Tuple) (v : V)
    (f : Module.Dual Bit (I → Bit)) (odd : f (flag owner v) = 1) (m : Tuple) :
    ∃ i, owner i = v ∧ dot m (x i) = dot m (fun j => f (entry owner x v j)) := by
  let y := dot m (fun j => f (entry owner x v j))
  by_contra fail
  have h : (∑ j, m j • entry owner x v j) + y • flag owner v = flag owner v := by
    funext i
    by_cases hi : owner i = v
    · have neq : dot m (x i) ≠ y := fun e => fail ⟨i, hi, e⟩
      simpa [Finset.sum_apply, entry, supported, flag, hi, dot] using bits _ _ neq
    · simp [Finset.sum_apply, entry, supported, flag, hi]
  have eq := congrArg f h
  rw [map_add, map_sum, map_smul, odd] at eq
  have ey : ∑ j, f (m j • entry owner x v j) = y := by
    simp [y, dot]
  rw [ey, smul_eq_mul, mul_one] at eq
  have zero : ∀ z : Bit, z + z = 0 := by decide
  exact zero_ne_one ((zero y).symm.trans eq)

/-- U is the subspace of attainable Bob values on enabled tuples.
    Toggling one edge's intercept or slope supplies the two generators.
    The ports include both endpoints of each edge. -/
theorem project [Fintype V] (owner : I → V) (x : I → Tuple)
    (wire : V → Port → E) (cover : ∀ e, ∃ v j, wire v j = e)
    (conn : ∀ p : V → Bit, (∀ v w i j, wire v i = wire w j → p v = p w) →
      ∀ v w, p v = p w)
    (U : Submodule Bit (I → Bit)) (charge : V → Bit)
    (constant : ∀ v w i j, wire v i = wire w j → v ≠ w →
      flag owner v + flag owner w ∈ U)
    (slope : ∀ v w i j, wire v i = wire w j →
      entry owner x v i + entry owner x w j ∈ U)
    (outside : charge ∘ owner ∉ U) :
    ∃ a : E → Bit, ∀ v m, ∃ i, owner i = v ∧ dot m (x i) = dot m (a ∘ wire v) := by
  classical
  obtain ⟨f, hf, hz⟩ := U.exists_dual_map_eq_bot_of_nmem outside inferInstance
  have zero : ∀ z ∈ U, f z = 0 := by
    intro z h
    have : f z ∈ U.map f := ⟨z, h, rfl⟩
    simpa [hz] using this
  have agree : ∀ v w i j, wire v i = wire w j →
      f (entry owner x v i) = f (entry owner x w j) := by
    intro v w i j h
    apply cancel
    rw [← map_add]
    exact zero _ (slope v w i j h)
  have odd := common owner charge f hf (conn (fun v => f (flag owner v)) (by
    intro v w i j h
    by_cases equal : v = w
    · rw [equal]
    apply cancel
    rw [← map_add]
    exact zero _ (constant v w i j h equal)))
  choose s t h using cover
  let a : E → Bit := fun e => f (entry owner x (s e) (t e))
  refine ⟨a, ?_⟩
  intro v m
  have heq : a ∘ wire v = fun j => f (entry owner x v j) := by
    funext j
    exact agree _ _ _ _ (h (wire v j))
  rw [heq]
  exact hit owner x v f (odd v) m

#print axioms rounds
#print axioms cut
#print axioms common
#print axioms hit
#print axioms project
end SplitReview

namespace SplitReview

/-- A local equation holding on the old row holds after all 15 nonzero
    tests. For the constant equation we need some point, obtained with
    any nonzero test. -/
theorem preserve (Z : Tuple → Prop) (y : Tuple)
    (on : ∀ m : Tuple, m ≠ 0 → ∃ x, Z x ∧ dot m x = dot m y)
    (m : Tuple) (rhs : Bit) (h : ∀ x, Z x → dot m x = rhs) :
    dot m y = rhs := by
  by_cases hm : m = 0
  · obtain ⟨x, hx, _⟩ := on (fun _ => 1) (by
      intro e
      have : (1 : Bit) = 0 := congrFun e 0
      exact one_ne_zero this)
    simpa [hm, dot] using h x hx
  · obtain ⟨x, hx, he⟩ := on m hm
    exact he.symm.trans (h x hx)

/-- On every input the transformed word belongs to a required side.
    The separator has no monotonicity hypothesis. -/
theorem transfer {Word : Type} (extend : Word → Word)
    (pos neg sep : Word → Prop)
    (maps : ∀ x, ¬neg x → pos (extend x))
    (keeps : ∀ x, neg x → neg (extend x))
    (yes : ∀ x, pos x → sep x) (no : ∀ x, neg x → ¬sep x) (x : Word) :
    sep (extend x) ↔ ¬neg x :=
  ⟨fun h hx => no _ (keeps x hx) h, fun h => yes _ (maps x h)⟩

#print axioms preserve
#print axioms transfer
end SplitReview
