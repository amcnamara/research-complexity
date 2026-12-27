import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pigeonhole

/-!
A finite version of the image argument. The geometric construction in image.md
supplies HasCubes. No conversion from arbitrary circuits to certificates is assumed.
-/
namespace ListImage

abbrev Bits (n : ℕ) := Fin n → Bool

def zero (n : ℕ) : Bits n := fun _ => false
def diff {n : ℕ} (u v : Bits n) : Bits n := fun i => u i != v i

variable {X Q I : Type} {b d r : ℕ}

/-- A conjunction of individual query answers. -/
def Sat (ask : Q → X → Bool) (L : List (Q × Bool)) (x : X) : Prop :=
  ∀ p ∈ L, ask p.1 x = p.2

/-- Every short conjunction meeting D contains a punctured cube.
The last line is the affine identity needed for a query on that cube. -/
def HasCubes (ask : Q → X → Bool) (D : X → Prop) (b r : ℕ) : Prop :=
  ∀ L : List (Q × Bool), L.length ≤ r → (∃ x, Sat ask L x ∧ D x) →
    ∃ e : Bits b → X, (∀ u, Sat ask L (e u)) ∧
      (∀ u, D (e u) ↔ u ≠ zero b) ∧
      ∀ q u v, ask q (e u) = ask q (e v) →
        ask q (e (diff u v)) = ask q (e (zero b))

/-- The d equations can depend on both the input and the output index.
Use constant queries for any padding. -/
def Certified (ask : Q → X → Bool) (F : X → I → Bool) (d : ℕ) : Prop :=
  ∀ x i, ∃ t : Fin d → Q, ∀ z, (∀ j, ask (t j) z = ask (t j) x) → F z i = F x i

variable {ask : Q → X → Bool} {D : X → Prop} {F : X → I → Bool}

/-- A path at the missing point cannot distinguish it from all yes inputs. -/
theorem split (hd : d < b) (hc : HasCubes ask D b r) (ht : Certified ask F d)
    (hex : ∀ x y, D x → ¬ D y → F x ≠ F y)
    (L : List (Q × Bool)) (hL : L.length ≤ r) (x : X) (hx : Sat ask L x) (dx : D x) :
    ∃ i z, Sat ask L z ∧ D z ∧ F z i ≠ F x i := by
  obtain ⟨e, he, de, aff⟩ := hc L hL ⟨x, hx, dx⟩
  have hno : ¬ D (e (zero b)) := fun h => (de _).mp h rfl
  have hi : ∃ i, F (e (zero b)) i ≠ F x i := by
    by_contra! h
    exact hex x _ dx hno (funext h).symm
  obtain ⟨i, hi⟩ := hi
  obtain ⟨t, tg⟩ := ht (e (zero b)) i
  have lt : Fintype.card (Bits d) < Fintype.card (Bits b) := by
    simp only [Bits, Fintype.card_pi_const, Fintype.card_bool]
    exact Nat.pow_lt_pow_right (by decide) hd
  obtain ⟨u, v, ne, eq⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun a : Bits b => fun j : Fin d => ask (t j) (e a)) lt
  have hn : diff u v ≠ zero b := by
    intro h
    apply ne
    funext j
    simpa [diff, zero] using congrFun h j
  have same := tg (e (diff u v)) (fun j => aff _ u v (congrFun eq j))
  exact ⟨i, e (diff u v), he _, (de _).mpr hn, fun h => hi (same.symm.trans h)⟩

/-- k splits give at least 2^k distinct images. The last split needs the
cube before, not after, the final d new equations. -/
theorem image_bound (hd : d < b) (hc : HasCubes ask D b r) (ht : Certified ask F d)
    (hex : ∀ x y, D x → ¬ D y → F x ≠ F y)
    (k : ℕ) (L : List (Q × Bool)) (budget : L.length + k * d ≤ r + d)
    (hit : ∃ x, Sat ask L x ∧ D x)
    (Y : Finset (I → Bool)) (cover : ∀ x, Sat ask L x → D x → F x ∈ Y) :
    2 ^ k ≤ Y.card := by
  classical
  induction k generalizing L Y with
  | zero =>
    obtain ⟨x, hx, dx⟩ := hit
    exact Finset.one_le_card.mpr ⟨F x, cover x hx dx⟩
  | succ k ih =>
    rw [Nat.succ_mul] at budget
    obtain ⟨x, hx, dx⟩ := hit
    obtain ⟨i, z, hz, dz, ne⟩ := split hd hc ht hex L (by omega) x hx dx
    have side (p : (I → Bool) → Prop) [DecidablePred p] (a : X) (ha : Sat ask L a)
        (da : D a) (hp : ∀ y, y i = F a i → p y) : 2 ^ k ≤ (Y.filter p).card := by
      obtain ⟨t, tg⟩ := ht a i
      let W := List.ofFn fun j => (t j, ask (t j) a)
      have sub (u : X) : Sat ask (L ++ W) u ↔
          Sat ask L u ∧ ∀ j, ask (t j) u = ask (t j) a := by
        simp [Sat, W, List.mem_ofFn, or_imp, forall_and]
      apply ih (L ++ W) (by simp only [List.length_append, W, List.length_ofFn]; omega)
        ⟨a, (sub a).mpr ⟨ha, fun _ => rfl⟩, da⟩
      intro u hu du
      obtain ⟨hl, hw⟩ := (sub u).mp hu
      exact Finset.mem_filter.mpr ⟨cover u hl du, hp _ (tg u hw)⟩
    have first := side (fun y => y i = F x i) x hx dx (fun _ h => h)
    have second := side (fun y => ¬ y i = F x i) z hz dz
      (fun _ h h' => ne (h.symm.trans h'))
    have total := Finset.filter_card_add_filter_neg_card_eq_card
      (s := Y) (fun y => y i = F x i)
    rw [Nat.pow_succ]
    omega

end ListImage

#print axioms ListImage.split
#print axioms ListImage.image_bound
