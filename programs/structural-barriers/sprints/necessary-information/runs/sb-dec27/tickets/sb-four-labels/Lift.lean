import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Option

/-! Transfer an exact binary bound on one expanded observer alphabet to
    arbitrary separate labels at the same supplier budget. -/

namespace FourLabels

open scoped Classical

abbrev Bits (n : ℕ) := Fin n → Bool

variable {X Y Z L T : Type} {p q : ℕ}

def Realizable (P : X → Z → Prop) (Q : Y → Z → Prop) (f : Y → Z → Bool)
    (p q : ℕ) : Prop :=
  ∃ (A : X → Bits p) (B : Bits p → Y → Bits q) (D : Bits q → Z → Bool),
    ∀ x y z, P x z → Q y z → D (B (A x) y) z = f y z

/-- Uniform guarantee only for the original supplier relation and this observer type. -/
def Binary (P : X → Z → Prop) (Y : Type) (p q : ℕ) : Prop :=
  ∀ (Q : Y → Z → Prop) (f : Y → Z → Bool)
    (bit : X → Y → Bool) (read : Bool → Z → Bool),
    (∃ x y z, P x z ∧ Q y z) →
    (∀ x y z, P x z → Q y z → f y z = read (bit x y) z) →
    Realizable P Q f p q

noncomputable def pack (T : Type) [Fintype T] (q : ℕ) :
    (T → Bits q) ≃ Bits (Fintype.card T * q) :=
  (Equiv.curry T (Fin q) Bool).symm.trans
    (Equiv.arrowCongr
      (Fintype.equivFinOfCardEq (by rw [Fintype.card_prod, Fintype.card_fin]))
      (Equiv.refl Bool))

variable {P : X → Z → Prop} {Q : Y → Z → Prop} {f : Y → Z → Bool}

/-- All blocks share A and D, even when the bit cost q is zero. -/
theorem transfer [Fintype T] (β : X → Y → L) (D₂ : L → Z → Bool)
    (test : T → L → Bool) (pick : Z → T) (post : Z → Bool → Bool)
    (fac : ∀ z l, D₂ l z = post z (test (pick z) l))
    (legal : ∃ x y z, P x z ∧ Q y z)
    (ok : ∀ x y z, P x z → Q y z → f y z = D₂ (β x y) z)
    (binary : Binary P (Y × T) p q) :
    Realizable P Q f p (Fintype.card T * q) := by
  let Q' : Y × T → Z → Prop := fun u z => Q u.1 z ∧ u.2 = pick z
  have live : ∃ x u z, P x z ∧ Q' u z := by
    obtain ⟨x, y, z, hp, hq⟩ := legal
    exact ⟨x, (y, pick z), z, hp, hq, rfl⟩
  have eq : ∀ x u z, P x z → Q' u z →
      f u.1 z = post z (test u.2 (β x u.1)) := by
    intro x u z hp h
    obtain ⟨hq, hj⟩ := h
    rw [ok x u.1 z hp hq, fac, hj]
  obtain ⟨A, B, D, correct⟩ :=
    binary Q' (fun u => f u.1) (fun x u => test u.2 (β x u.1))
      (fun e z => post z e) live eq
  refine ⟨A, fun a y => pack T q (fun i => B a (y, i)),
    fun m z => D ((pack T q).symm m (pick z)) z, ?_⟩
  intro x y z hp hq
  simp only [Equiv.symm_apply_apply]
  exact correct x (y, pick z) z hp ⟨hq, rfl⟩

/-- The base label is none. Each nonzero predicate on I gives one test. -/
abbrev Tests (I : Type) := {t : I → Bool // ¬t = fun _ => false}

variable {I : Type}

def evalTest (t : Tests I) (l : Option I) : Bool := l.elim false t.val

theorem test_count (I : Type) [Fintype I] [DecidableEq I] :
    Fintype.card (Tests I) = 2 ^ Fintype.card I - 1 := by
  unfold Tests
  rw [Fintype.card_subtype_compl (fun t : I → Bool => t = fun _ => false),
    Fintype.card_subtype_eq, Fintype.card_fun, Fintype.card_bool]

theorem factor [Nonempty I] (c : Option I → Bool) :
    ∃ t : Tests I, ∃ g : Bool → Bool, ∀ l, c l = g (evalTest t l) := by
  let u := fun i : I => c (some i) ^^ c none
  by_cases h : u = fun _ => false
  · obtain ⟨i⟩ := ‹Nonempty I›
    have ne : ¬(fun _ : I => true) = fun _ => false := by
      intro e
      exact Bool.noConfusion (congrFun e i)
    refine ⟨⟨_, ne⟩, fun _ => c none, ?_⟩
    rintro (_ | j)
    · rfl
    · have h' : (c (some j) ^^ c none) = false := congrFun h j
      cases h₁ : c (some j) <;> cases h₂ : c none <;> simp_all only [Bool.xor_true,
        Bool.xor_false, Bool.not_false, Bool.true_eq_false, Bool.not_true]
  · refine ⟨⟨u, h⟩, fun e => e ^^ c none, ?_⟩
    rintro (_ | j)
    · change c none = (false ^^ c none)
      simp
    · change c (some j) = ((c (some j) ^^ c none) ^^ c none)
      rw [Bool.xor_assoc, Bool.xor_self, Bool.xor_false]

theorem fixed_labels [Nonempty I] [Fintype I] [DecidableEq I]
    (β : X → Y → Option I) (D₂ : Option I → Z → Bool)
    (legal : ∃ x y z, P x z ∧ Q y z)
    (ok : ∀ x y z, P x z → Q y z → f y z = D₂ (β x y) z)
    (binary : Binary P (Y × Tests I) p q) :
    Realizable P Q f p ((2 ^ Fintype.card I - 1) * q) := by
  have hf := fun z : Z => factor (fun l => D₂ l z)
  let pick := fun z => Classical.choose (hf z)
  have hg : ∀ z, ∃ g : Bool → Bool, ∀ l, D₂ l z = g (evalTest (pick z) l) :=
    fun z => Classical.choose_spec (hf z)
  rw [← test_count I]
  exact transfer β D₂ evalTest pick (fun z => Classical.choose (hg z))
    (fun z => Classical.choose_spec (hg z)) legal ok binary

theorem four (β : X → Y → Option (Fin 3)) (D₂ : Option (Fin 3) → Z → Bool)
    (legal : ∃ x y z, P x z ∧ Q y z)
    (ok : ∀ x y z, P x z → Q y z → f y z = D₂ (β x y) z)
    (binary : Binary P (Y × Tests (Fin 3)) p q) :
    Realizable P Q f p (7 * q) := by
  have h := fixed_labels β D₂ legal ok binary
  rw [Fintype.card_fin] at h
  exact h

#print axioms transfer
#print axioms fixed_labels
#print axioms four

end FourLabels
