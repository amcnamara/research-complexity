import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! Count specializations of generic comparison records and tight-row sets. -/
namespace PinCheck

abbrev Sign := Option Bool

/-- At equal prefixes, the next test vanishes identically for both generic
points, or for neither. After a strict fork there is no further condition. -/
def Compatible : List Sign → List Sign → Prop
  | [], [] => True
  | none :: p, none :: q => Compatible p q
  | some a :: p, some b :: q => a = b → Compatible p q
  | _, _ => False

/-- A boundary comparison can keep its sign or become a tie. -/
def Specializes : List Sign → List Sign → Prop
  | [], [] => True
  | a :: p, b :: q => (b = none ∨ b = a) ∧ Specializes p q
  | _, _ => False

def cost : List Sign → ℕ
  | [] => 0
  | none :: p => cost p
  | some _ :: p => cost p + 1

/-- At a generic strict event store the generic branch and whether it survives.
Pad the unused tail. No positions, tests or paths are supplied to the decoder. -/
def bitPair : List Sign → List Sign → ℕ → Bool × Bool
  | none :: p, _ :: q, i => bitPair p q i
  | some a :: _, b :: _, 0 => (a, b.isSome)
  | some _ :: p, _ :: q, i+1 => bitPair p q i
  | _, _, _ => (false, false)

private theorem flag {a : Bool} {u v : Sign}
    (hu : u = none ∨ u = some a) (hv : v = none ∨ v = some a)
    (h : u.isSome = v.isSome) : u = v := by
  rcases hu with rfl | rfl <;> rcases hv with rfl | rfl <;> simp_all

theorem decode {p q u v : List Sign} {s : ℕ}
    (hpq : Compatible p q) (hu : Specializes p u) (hv : Specializes q v)
    (bound : cost p ≤ s)
    (eq : ∀ i < s, bitPair p u i = bitPair q v i) : u = v := by
  induction p generalizing q u v s with
  | nil =>
    cases q <;> cases u <;> cases v <;> simp_all [Compatible, Specializes]
  | cons a p ih =>
    cases q with
    | nil => simp [Compatible] at hpq
    | cons b q =>
      cases u with
      | nil => simp [Specializes] at hu
      | cons x u =>
        cases v with
        | nil => simp [Specializes] at hv
        | cons y v =>
          simp only [Specializes] at hu hv
          cases a <;> cases b <;> simp only [Compatible] at hpq
          · have hx : x = none := hu.1.elim id id
            have hy : y = none := hv.1.elim id id
            exact congrArg₂ List.cons (hx.trans hy.symm)
              (ih hpq hu.2 hv.2 (by simpa [cost] using bound : cost p ≤ s)
                (by simpa only [bitPair] using eq))
          · rename_i a b
            cases s with
            | zero => simp [cost] at bound
            | succ s =>
              have first := eq 0 (Nat.zero_lt_succ _)
              simp only [bitPair, Prod.mk.injEq] at first
              obtain ⟨rfl, heq⟩ := first
              refine congrArg₂ List.cons (flag hu.1 hv.1 heq)
                (ih (hpq rfl) hu.2 hv.2 (by simpa [cost] using bound : cost p ≤ s) ?_)
              intro i hi
              simpa only [bitPair] using eq (i+1) (Nat.succ_lt_succ hi)

theorem faceCount {F : Type} [Fintype F] (p b : F → List Sign) (s : ℕ)
    (generic : ∀ x y, Compatible (p x) (p y))
    (boundary : ∀ x, Specializes (p x) (b x))
    (budget : ∀ x, cost (p x) ≤ s) (distinct : Function.Injective b) :
    Fintype.card F ≤ 4 ^ s := by
  let code : F → Fin s → Bool × Bool := fun x i => bitPair (p x) (b x) i.val
  have inj : Function.Injective code := by
    intro x y heq
    exact distinct (decode (generic x y) (boundary x) (boundary y) (budget x)
      (fun i hi => congrFun heq ⟨i, hi⟩))
  simpa [Fintype.card_fun, Fintype.card_prod] using Fintype.card_le_of_injective code inj

/-- Each whole boundary preimage has its own tight set, included in the
tight set for at least one local optimizer. The choice need not be unique. -/
theorem tightCount {F J Row : Type} [Fintype F] [Fintype J]
    (localRows : J → Finset Row) (boundaryRows : F → Finset Row)
    (recover : Function.Injective boundaryRows)
    (cover : ∀ x, ∃ a, boundaryRows x ⊆ localRows a)
    (T : ℕ) (bound : ∀ a, (localRows a).card ≤ T) :
    Fintype.card F ≤ Fintype.card J * 2 ^ T := by
  classical
  have incl : Finset.univ.image boundaryRows ⊆
      Finset.univ.biUnion (fun a => (localRows a).powerset) := by
    intro w hw
    obtain ⟨x, _, rfl⟩ := Finset.mem_image.mp hw
    obtain ⟨a, h⟩ := cover x
    exact Finset.mem_biUnion.mpr ⟨a, Finset.mem_univ _, Finset.mem_powerset.mpr h⟩
  calc
    _ = (Finset.univ.image boundaryRows).card := by
      rw [Finset.card_image_of_injective _ recover, Finset.card_univ]
    _ ≤ _ := Finset.card_le_card incl
    _ ≤ ∑ a : J, (localRows a).powerset.card := Finset.card_biUnion_le
    _ ≤ ∑ _a : J, 2 ^ T := by
      apply Finset.sum_le_sum
      intro a _
      rw [Finset.card_powerset]
      exact Nat.pow_le_pow_right (by decide) (bound a)
    _ = _ := by simp

#print axioms decode
#print axioms faceCount
#print axioms tightCount
end PinCheck
