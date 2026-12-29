import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Lattice.Fold

/- Abstract tail obstruction and finite history test. See pairs.md for the machine model. -/
namespace ForcedBit

variable {X V : Type}

/-- If no finite decoder works eventually, one profile supports both labels
arbitrarily far out. The relation may leave inputs unlabelled. -/
theorem commonProfile [Fintype V] (label : X → Bool → Prop) (size : X → ℕ)
    (profile : X → V)
    (miss : ∀ (d : V → Bool) (n : ℕ), ∃ x b,
      n ≤ size x ∧ label x b ∧ d (profile x) ≠ b) :
    ∃ v, ∀ (b : Bool) (n : ℕ), ∃ x, n ≤ size x ∧ label x b ∧ profile x = v := by
  classical
  by_contra h
  have absent : ∀ v, ∃ b n, ∀ x, n ≤ size x → label x b → profile x ≠ v := by
    intro v
    by_contra bad
    apply h
    refine ⟨v, fun b n => ?_⟩
    by_contra fail
    exact bad ⟨b, n, fun x hx hl hv => fail ⟨x, hx, hl, hv⟩⟩
  choose lost cut off using absent
  obtain ⟨x, b, hx, hl, hm⟩ := miss (fun v => !(lost v)) (Finset.univ.sup cut)
  have he : lost (profile x) = b := by
    cases hbit : lost (profile x) <;> cases b <;> simp_all only [Bool.not_true,
      Bool.not_false, not_true_eq_false, not_false_eq_true]
  exact off (profile x) x (le_trans (Finset.le_sup (Finset.mem_univ _)) hx)
    (he.symm ▸ hl) rfl

abbrev Word (t : ℕ) := Fin t → Bool

variable {t : ℕ} {C : Type}

/-- At each round the predictor can use the whole past. Equal predictions on
the two possible current descriptions make the induced bit a past-only function. -/
def Causal (f : Word t → Word t) : Prop :=
  ∀ u v i, (∀ j, j < i → u j = v j) → f u i = f v i

def errors (f : Word t → Word t) (u : Word t) : Word t :=
  fun i => xor (f u i) (u i)

theorem errorsInjective {f : Word t → Word t} (hf : Causal f) :
    Function.Injective (errors f) := by
  intro u v h
  funext i
  induction i using WellFoundedLT.induction with
  | ind i ih =>
    have hi := congrFun h i
    unfold errors at hi
    simp only [hf u v i ih] at hi
    cases hbit : f v i <;> simp [hbit] at hi <;> exact hi

/-- A forbidden set may depend on the code, including the choice of advice. -/
theorem escapingWord [Fintype C] (f : C → Word t → Word t)
    (hf : ∀ c, Causal (f c)) (bad : C → Finset (Word t))
    (small : (∑ c, (bad c).card) < 2 ^ t) :
    ∃ u, ∀ c, errors (f c) u ∉ bad c := by
  classical
  by_contra h
  have hits : ∀ u, ∃ c, errors (f c) u ∈ bad c := by
    intro u
    by_contra miss
    exact h ⟨u, fun c hc => miss ⟨c, hc⟩⟩
  choose pick hpick using hits
  let encode (u : Word t) : Σ c, ↥(bad c) := ⟨pick u, errors (f (pick u)) u, hpick u⟩
  have injective : Function.Injective encode := by
    intro u v he
    have hc : pick u = pick v := congrArg Sigma.fst he
    have hw := congrArg (fun z : Σ c, ↥(bad c) => z.2.val) he
    change errors (f (pick u)) u = errors (f (pick v)) v at hw
    rw [hc] at hw
    exact errorsInjective (hf _) hw
  have hc := Fintype.card_le_of_injective encode injective
  simp only [Word, Fintype.card_fun, Fintype.card_bool, Fintype.card_fin,
    Fintype.card_sigma, Fintype.card_coe] at hc
  exact (Nat.not_le_of_gt small) hc

#print axioms commonProfile
#print axioms errorsInjective
#print axioms escapingWord

end ForcedBit

namespace ForcedBit

variable {X C : Type} {t : ℕ}

abbrev Rows (X : Type) (t : ℕ) := Fin t → Bool → X
abbrev Past (X : Type) (t : ℕ) := Fin t → Option (X × Bool)
abbrev Reader (X C : Type) (t : ℕ) := C → Fin t → Past X t → X → Bool

def history (r : Rows X t) (u : Word t) (i : Fin t) : Past X t :=
  fun j => if j < i then some (r j (u j), u j) else none

def tests (p : Reader X C t) (r : Rows X t) (i : Fin t) (x : X) :
    C → Word t → Bool := fun c u => p c i (history r u i) x

def output (p : Reader X C t) (r : Rows X t) (c : C) (u : Word t) : Word t :=
  fun i => tests p r i (r i (u i)) c u

/-- Each row contains one forced instance of each colour. Each entry starts
above the minimum and beyond the gap required by the preceding entries. -/
def ValidAt (label : X → Bool → Prop) (size gap : ℕ → ℕ) (width : X → ℕ)
    (r : Rows X t) (i : Fin t) : Prop :=
  (∀ b, label (r i b) b) ∧
  size i.val ≤ width (r i false) ∧
  gap (width (r i false)) ≤ width (r i true) ∧
  ∀ j, j < i → gap (width (r j true)) ≤ width (r i false)

/-- Finite composition. A look-up table on a finite frozen menu is assumed
to miss a forced bit on each tail. No algorithm for choosing the table is assumed. -/
theorem pairedRows [Nonempty X] [Fintype C] (label : X → Bool → Prop)
    (width : X → ℕ) (lower gap : ℕ → ℕ) (p : Reader X C t)
    (miss : ∀ r i (d : (C → Word t → Bool) → Bool) n, ∃ x b,
      n ≤ width x ∧ label x b ∧ d (tests p r i x) ≠ b) :
    ∃ r, ∀ i, ValidAt label lower gap width r i ∧
      tests p r i (r i false) = tests p r i (r i true) := by
  classical
  suffices build : ∀ k ≤ t, ∃ r, ∀ i : Fin t, i.val < k →
      ValidAt label lower gap width r i ∧
        tests p r i (r i false) = tests p r i (r i true) by
    obtain ⟨r, hr⟩ := build t le_rfl
    exact ⟨r, fun i => hr i i.isLt⟩
  intro k
  induction k with
  | zero =>
    intro _
    exact ⟨fun _ _ => Classical.arbitrary X, fun i hi => by omega⟩
  | succ k ih =>
    intro hk
    obtain ⟨r, hr⟩ := ih (by omega)
    let i : Fin t := ⟨k, hk⟩
    obtain ⟨v, hv⟩ := commonProfile label width (tests p r i) (miss r i)
    let bound := Finset.univ.sup fun j => gap (width (r j true))
    obtain ⟨x, hx, hfx, ex⟩ := hv false (max (lower k) bound)
    obtain ⟨y, hy, hfy, ey⟩ := hv true (gap (width x))
    let s : Rows X t := fun j b => if j = i then (if b then y else x) else r j b
    have eqOld (j : Fin t) (hj : j < i) : s j = r j := by
      funext b
      simp [s, ne_of_lt hj]
    have same (j : Fin t) (hj : j ≤ i) (z : X) :
        tests p s j z = tests p r j z := by
      funext c u
      have he : history s u j = history r u j := by
        funext l
        by_cases h : l < j
        · simp [history, h, eqOld l (lt_of_lt_of_le h hj)]
        · simp [history, h]
      simp only [tests, he]
    refine ⟨s, fun j hj => ?_⟩
    have hj' : j ≤ i := Nat.le_of_lt_succ hj
    rcases lt_or_eq_of_le hj' with past | rfl
    · obtain ⟨⟨h₁, h₂, h₃, h₄⟩, h₅⟩ := hr j past
      rw [same j hj', same j hj', eqOld j past]
      refine ⟨⟨?_, ?_, ?_, ?_⟩, h₅⟩
      · rwa [eqOld j past]
      · rwa [eqOld j past]
      · rwa [eqOld j past]
      · intro l hl
        rw [eqOld j past, eqOld l (lt_trans hl past)]
        exact h₄ l hl
    · have sx : s i false = x := by simp [s]
      have sy : s i true = y := by simp [s]
      refine ⟨⟨?_, ?_, ?_, ?_⟩, ?_⟩
      · intro b
        cases b
        · rwa [sx]
        · rwa [sy]
      · rw [sx]
        exact le_trans (le_max_left _ _) hx
      · rwa [sx, sy]
      · intro l hl
        rw [sx, eqOld l hl]
        exact le_trans (Finset.le_sup (f := fun j => gap (width (r j true)))
          (Finset.mem_univ l)) (le_trans (le_max_right _ _) hx)
      · rw [sx, sy, same i le_rfl, same i le_rfl, ex, ey]

theorem pairedCausal (p : Reader X C t) (r : Rows X t)
    (he : ∀ i, tests p r i (r i false) = tests p r i (r i true))
    (c : C) : Causal (output p r c) := by
  intro u v i hu
  have past : history r u i = history r v i := by
    funext j
    by_cases h : j < i
    · simp [history, h, hu j h]
    · simp [history, h]
  have both (b : Bool) : tests p r i (r i b) = tests p r i (r i true) := by
    cases b
    · exact he i
    · rfl
  unfold output
  rw [both (u i), both (v i)]
  simp only [tests, past]

#print axioms pairedRows
#print axioms pairedCausal

end ForcedBit

namespace ForcedBit

/-- One legal sequence simultaneously defeats all the listed success criteria. -/
theorem blockTest {X C : Type} {t : ℕ} [Nonempty X] [Fintype C]
    (label : X → Bool → Prop) (width : X → ℕ) (lower gap : ℕ → ℕ)
    (p : Reader X C t)
    (miss : ∀ r i (d : (C → Word t → Bool) → Bool) n, ∃ x b,
      n ≤ width x ∧ label x b ∧ d (tests p r i x) ≠ b)
    (bad : C → Finset (Word t)) (small : (∑ c, (bad c).card) < 2 ^ t) :
    ∃ (r : Rows X t) (u : Word t), (∀ i, ValidAt label lower gap width r i) ∧
      ∀ c, errors (output p r c) u ∉ bad c := by
  obtain ⟨r, hr⟩ := pairedRows label width lower gap p miss
  obtain ⟨u, hu⟩ := escapingWord (output p r)
    (pairedCausal p r (fun i => (hr i).2)) bad small
  exact ⟨r, u, fun i => (hr i).1, hu⟩

#print axioms blockTest

end ForcedBit
