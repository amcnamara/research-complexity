import Mathlib.Data.Fintype.BigOperators
import Mathlib.Logic.Function.Basic

/- Counting after queries of all Boolean functions on the current candidates. -/
namespace Profiles

variable {H P : Type}

def Passes (F : (H → Bool) → P) (x : H) : Prop :=
  ∀ g h, F g = F h → g x = h x

theorem actual {F : (H → Bool) → P} {x : H} (D : P → Bool)
    (ok : ∀ g, D (F g) = g x) : Passes F x :=
  fun g h e => (ok g).symm.trans ((congrArg D e).trans (ok h))

theorem count [Fintype P] (F : (H → Bool) → P)
    {S : Type} [Fintype S] (label : S → H) (inj : Function.Injective label)
    (pass : ∀ x, Passes F (label x)) :
    2 ^ Fintype.card S ≤ Fintype.card P := by
  classical
  let lift : (S → Bool) → H → Bool :=
    fun g => Function.extend label g (fun _ => false)
  have one : Function.Injective (fun g => F (lift g)) := by
    intro g h eq
    funext x
    have same := pass x (lift g) (lift h) eq
    simpa only [lift, inj.extend_apply] using same
  have card := Fintype.card_le_of_injective _ one
  simpa only [Fintype.card_fun, Fintype.card_bool] using card

theorem list_bound {q : ℕ} (F : (H → Bool) → Fin q → Bool)
    {S : Type} [Fintype S] (label : S → H) (inj : Function.Injective label)
    (pass : ∀ x, Passes F (label x)) : Fintype.card S ≤ q := by
  have h := count F label inj pass
  rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_fin] at h
  by_contra! bad
  exact Nat.not_lt_of_ge h (Nat.pow_lt_pow_right (by decide : 1 < 2) bad)

theorem collision [Fintype P] {q : ℕ} (F : (Fin q → Bool) → P)
    (small : Fintype.card P < 2 ^ q) :
    ∃ i g h, F g = F h ∧ g i ≠ h i := by
  by_contra no
  have pass : ∀ i, Passes F (id i) := by
    intro i g h eq
    exact Classical.byContradiction fun ne => no ⟨i, g, h, eq, ne⟩
  have n := count F id Function.injective_id pass
  rw [Fintype.card_fin] at n
  exact Nat.not_lt_of_ge n small

/- Known labels include the two anchors and all advised names.
   Distinct profiles cannot both be the one omitted name. -/
def orient (known : P → Option Bool) (u v : P) : Bool :=
  match known u with
  | .some b => b
  | .none => !(known v).getD false

theorem anchor (D : P → Bool) (known : P → Option Bool)
    (sound : ∀ p b, known p = some b → D p = b)
    (unique : ∀ p r, known p = none → known r = none → p = r)
    (u v : P) (b : Bool) (pos : D u = b) (neg : D v = !b) :
    orient known u v = b := by
  cases hu : known u with
  | some a => simpa only [orient, hu] using (sound u a hu).symm.trans pos
  | none =>
    cases hv : known v with
    | none =>
      have eq := unique u v hu hv
      rw [eq, neg] at pos
      cases b <;> contradiction
    | some a =>
      have ha := (sound v a hv).symm.trans neg
      simp [orient, hu, hv, ha]

#print axioms actual
#print axioms count
#print axioms list_bound
#print axioms collision
#print axioms anchor
end Profiles
