import Std

/-!
The small-matching branch of the copying argument in copies.md.
A word in the receiving family is given by an index of type A.
Coordinates outside V have pairwise full projections. 'generates' below
expresses a union of selected, contained literal rows, one witness per hit.
-/

namespace Projection

section Routing

variable {Gate Tag Query : Type}

/-- Each arm chooses its predecessor without seeing the particular query.
All of a copy's queries traverse the same path under one control word. -/
theorem transport (next : Gate → Tag → Gate) (change : Query → Tag → Query)
    (receives : Gate → Query → Prop)
    (step : ∀ v q b, receives v q → receives (next v b) (change q b))
    (controls : List Tag) (v : Gate) :
    ∀ q, receives v q →
      receives (controls.foldl next v) (controls.foldl change q) := by
  induction controls generalizing v with
  | nil => exact fun _ h => h
  | cons b bs ih =>
    intro q h
    exact ih (next v b) (change q b) (step v q b h)

#print axioms transport

end Routing

variable {I A B : Type}

def Agrees (V : I → Bool) (s t : I → Bool) : Prop :=
  ∀ i, V i = true → s i = t i

def Determines (h : A → I → Bool) (V : I → Bool) (i : I) : Prop :=
  ∀ a b, Agrees V (h a) (h b) → h a i = h b i

def dropped (V : I → Bool) (sel : I → Bool → Bool) (i : I) : Bool :=
  !V i && !(sel i false && sel i true)

theorem recovered (h : A → I → Bool) (V : I → Bool)
    (sel : I → Bool → Bool)
    (full : ∀ i j, V i = false → V j = false → i ≠ j →
      ∀ x y, ∃ a, h a i = x ∧ h a j = y)
    (generates : ∀ i x a, h a i = x →
      ∃ j y, sel j y = true ∧ h a j = y ∧ ∀ b, h b j = y → h b i = x)
    (i : I) (lost : dropped V sel i = true) : Determines h V i := by
  obtain ⟨hi, missing⟩ : V i = false ∧ (sel i false = false ∨ sel i true = false) := by
    simpa [dropped] using lost
  have miss : ∃ x, sel i x = false := by
    rcases missing with h0 | h1
    · exact ⟨false, h0⟩
    · exact ⟨true, h1⟩
  obtain ⟨x, hx⟩ := miss
  have transfer (a b : A) (H : Agrees V (h a) (h b)) (hit : h a i = x) :
      h b i = x := by
    obtain ⟨j, y, kept, hj, subset⟩ := generates i x a hit
    have diff : i ≠ j := by
      intro eq
      subst j
      rw [← hj, hit, hx] at kept
      contradiction
    cases hv : V j with
    | true => exact subset b ((H j hv).symm.trans hj)
    | false =>
      obtain ⟨c, hc, cy⟩ := full i j hi hv diff (!x) y
      have bad := hc.symm.trans (subset c cy)
      cases x <;> contradiction
  intro a b eq
  have iff : h a i = x ↔ h b i = x :=
    ⟨transfer a b eq, transfer b a (fun j hj => (eq j hj).symm)⟩
  cases x <;> cases ea : h a i <;> cases eb : h b i <;> simp [ea, eb] at iff ⊢

/-- Count a selected literal once per sign per coordinate. -/
def cost (sel : I → Bool → Bool) : List I → Nat
  | [] => 0
  | i :: is => (sel i false).toNat + (sel i true).toNat + cost sel is

theorem count (V : I → Bool) (sel : I → Bool → Bool) (xs : List I) :
    2 * xs.length ≤ cost sel xs + 2 * (xs.filter V).length +
      2 * (xs.filter (dropped V sel)).length := by
  induction xs with
  | nil => simp [cost]
  | cons i xs ih =>
    cases a : V i <;> cases b : sel i false <;> cases c : sel i true <;>
      simp [cost, List.filter_cons, a, b, c, Bool.toNat,
        show dropped V sel i = (!V i && !(sel i false && sel i true)) from rfl] <;> omega

theorem many (V : I → Bool) (sel : I → Bool → Bool) (xs : List I)
    (t q : Nat) (rounding : 3 * q ≤ t + 2)
    (evenBound : (xs.filter V).length + 2 ≤ 2 * q)
    (cap : cost sel xs + 2 * t ≤ 2 * xs.length) :
    q ≤ (xs.filter (dropped V sel)).length := by
  have h := count V sel xs
  omega

/-- Pull the dependency back along a coordinate map. The caller supplies
the permutation when using this for counting distinct coordinates. -/
theorem pull (h : A → I → Bool) (f : B → I → Bool)
    (π : I → I) (V W : I → Bool) (image : B → A)
    (agrees : ∀ b i, h (image b) i = f b (π i))
    (inside : ∀ j, V j = true → W (π j) = true)
    (i : I) (fixed : Determines h V i) : Determines f W (π i) := by
  intro a b eq
  rw [← agrees a i, ← agrees b i]
  apply fixed
  intro j hj
  rw [agrees, agrees]
  exact eq _ (inside j hj)

/-- Deleting coordinates determined by retained coordinates is lossless. -/
theorem deletion (h : A → I → Bool) (V D : I → Bool)
    (disjoint : ∀ i, V i = true → D i = false)
    (fixed : ∀ i, D i = true → Determines h V i)
    (a b : A) (outside : ∀ i, D i = false → h a i = h b i) : h a = h b := by
  funext i
  cases hD : D i with
  | false => exact outside i hD
  | true => exact fixed i hD a b (fun j hj => outside j (disjoint j hj))

#print axioms recovered
#print axioms count
#print axioms many
#print axioms pull
#print axioms deletion

end Projection
