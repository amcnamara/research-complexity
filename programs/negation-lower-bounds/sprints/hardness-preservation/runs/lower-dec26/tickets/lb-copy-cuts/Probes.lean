import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

/- Positive masks on data sites with separate tag sites. The type V
can represent the whole vector of cut bits. It need not be small. -/
namespace MaskProbe

open Finset

variable {a d k : ℕ} {T V W : Type}

abbrev Grid (a d : ℕ) := Fin a → Fin d → Bool
abbrev Sites (d : ℕ) (T : Type) := (Fin d → Bool) × (T → Bool)

def full : Sites d T := (fun _ => true, fun _ => true)
def missing (i : Fin d) : Sites d T := (fun b => decide (b ≠ i), fun _ => true)
def noTag [DecidableEq T] (j : T) : Sites d T :=
  (fun _ => true, fun b => decide (b ≠ j))

def slot (u : Grid a d) (l : Fin a) (j : T) (z : Sites d T) : Bool :=
  decide (∀ i, u l i = true ∨ z.1 i = true) && z.2 j

/-- Each word has its own vector of actual cut signals. Use those
at the top to choose one of the remaining sections. -/
def atTop (g : W → Sites d T → V) (P : W → Sites d T → V → Bool)
    (x : W) (z : Sites d T) := P x z (g x full)

theorem probe (u : Grid a d) (l : Fin a) (j : T) (i : Fin d)
    (g : Sites d T → V) (P : Sites d T → V → Bool)
    (real : ∀ z, P z (g z) = slot u l j z)
    (stable : g (missing i) = g full) :
    P (missing i) (g full) = u l i := by
  rw [← stable, real]
  have iff : (∀ b, u l b = true ∨ b ≠ i) ↔ u l i = true := by
    constructor
    · exact fun h => (h i).resolve_right (fun ne => ne rfl)
    · intro h b
      by_cases hb : b = i
      · exact Or.inl (hb.symm ▸ h)
      · exact Or.inr hb
  simp [slot, missing, iff]

theorem separate [DecidableEq T] (u : Grid a d) (l p : Fin a) (j j' : T)
    (g : Sites d T → V) (P Q : Sites d T → V → Bool)
    (realP : ∀ z, P z (g z) = slot u l j z)
    (realQ : ∀ z, Q z (g z) = slot u p j' z)
    (stable : g (noTag j) = g full) (diff : j' ≠ j) :
    (fun z => P z (g full)) ≠ (fun z => Q z (g full)) := by
  intro h
  have e := congrFun h (noTag j)
  simp only [← stable, realP, realQ] at e
  simp [slot, noTag, diff] at e

/-- The finite inequality (4). Each row has one chosen tag. Record
the actual top section of that slot. One k-set of data indices and
the k corresponding columns suffice for all rows together. -/
theorem count [Fintype W] (word : W → Grid a d) (unique : Function.Injective word)
    (tag : Fin a → T) (g : W → Sites d T → V)
    (P : Fin a → W → Sites d T → V → Bool)
    (real : ∀ l x z, P l x z (g x z) = slot (word x) l (tag l) z)
    (R : W → {s : Finset (Fin d) // s.card = k})
    (stable : ∀ x i, i ∉ (R x).val → g x (missing i) = g x full)
    (A : Fin a → Type) [∀ l, Fintype (A l)]
    (label : ∀ l, W → A l)
    (same : ∀ l x y, label l x = label l y → atTop g (P l) x = atTop g (P l) y) :
    Fintype.card W ≤ (∏ l, Fintype.card (A l)) * d.choose k * 2^(a*k) := by
  let K := {s : Finset (Fin d) // s.card = k}
  let enum (r : K) : Fin k ≃ ↥r.val :=
    (Fintype.equivFinOfCardEq (by simpa using r.property : Fintype.card ↥r.val = k)).symm
  let data (x : W) (p : Fin k) (l : Fin a) := word x l (enum (R x) p).val
  let code : W → ((∀ l, A l) × K) × (Fin k → Fin a → Bool) :=
    fun x => ((fun l => label l x, R x), data x)
  have inj : Function.Injective code := by
    intro x y eq
    obtain ⟨h, save⟩ := Prod.mk.inj eq
    obtain ⟨labels, hr⟩ := Prod.mk.inj h
    apply unique
    funext l i
    by_cases hi : i ∈ (R x).val
    · obtain ⟨p, hp⟩ := (enum (R x)).surjective ⟨i, hi⟩
      have e := congrFun (congrFun save p) l
      dsimp [data] at e
      rw [← hr, hp] at e
      exact e
    · have hj : i ∉ (R y).val := by rwa [← hr]
      have obs := congrFun (same l x y (congrFun labels l)) (missing i)
      dsimp [atTop] at obs
      rwa [probe _ _ _ i _ _ (real l x) (stable x i hi),
           probe _ _ _ i _ _ (real l y) (stable y i hj)] at obs
  have bound := Fintype.card_le_of_injective code inj
  simpa [K, Fintype.card_fun, pow_mul] using bound

#print axioms probe
#print axioms separate
#print axioms count

end MaskProbe
