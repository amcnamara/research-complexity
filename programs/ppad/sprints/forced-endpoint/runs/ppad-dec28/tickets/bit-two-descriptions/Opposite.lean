import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/- The two copies of A have fixed arrows right i -> left i.
A row records just the remaining port, with none meaning absent.
s = u gives one hole. Removing a second arrow gives two holes. -/
namespace Opposite
open Equiv Finset
open scoped Classical
noncomputable section
variable {A : Type} [DecidableEq A] (s : A)

def row (u : A) (f : Perm A) : A ⊕ A → Option A
  | .inl i => if f i = s ∨ f i = u then none else some (f i)
  | .inr j => if j = s ∨ j = u then none else some (f.symm j)

theorem missing (u : A) (f : Perm A) (i : A) :
    (row s u f (.inl i) = none ↔ i = f.symm s ∨ i = f.symm u) ∧
    (row s u f (.inr i) = none ↔ i = s ∨ i = u) := by
  constructor
  · by_cases h : f i = s <;> simp [row, Equiv.eq_symm_apply, h]
  · by_cases h : i = s <;> simp [row,h]

theorem reciprocal (u : A) (f : Perm A) (i j : A) :
    row s u f (.inl i) = some j ↔ row s u f (.inr j) = some i := by
  by_cases h : f i = j
  · subst j
    simp [row]
  · have h' : f.symm j ≠ i := fun e => h (f.symm_apply_eq.mp e).symm
    simp [row,h,h']

def change (f : Perm A) (r : A) : Perm A := (swap (f.symm s) r).trans f

theorem newSink (f : Perm A) (r : A) : (change s f r).symm s = r := by
  simp [change]

theorem out (f : Perm A) (r : A) : change s f r (f.symm s) = f r := by
  simp [change]

theorem twice (f : Perm A) (r : A) : change s (change s f r) (f.symm s) = f := by
  rw [change, newSink, swap_comm r (f.symm s)]
  ext i
  simp [change]

/-- The row table with two holes is literally the same on both sides. -/
theorem common (f : Perm A) (r : A) :
    row s (f r) (change s f r) = row s (f r) f := by
  funext z
  cases z with
  | inl i =>
    by_cases h : i = f.symm s
    · subst i
      simp [row, out]
    by_cases k : i = r
    · subst i
      simp [row,change]
    simp only [row, change, Equiv.trans_apply, swap_apply_of_ne_of_ne h k]
  | inr j =>
    by_cases h : j = s ∨ j = f r
    · simp [row,h]
    have a : f.symm j ≠ f.symm s := fun e => h (.inl (f.symm.injective e))
    have b : f.symm j ≠ r := fun e => h (.inr (f.symm_apply_eq.mp e))
    simp [row,change,swap_apply_of_ne_of_ne a b]

def key (f : Perm A) : A ⊕ A → A := Sum.elim id f.symm

theorem unchanged (f : Perm A) (r : A) (z : A ⊕ A) (h : key f z ≠ r) :
    row s s f z = row s (f r) f z := by
  cases z with
  | inl i =>
    change i ≠ r at h
    have a : f i ≠ f r := fun e => h (f.injective e)
    simp [row,a]
  | inr j =>
    change f.symm j ≠ r at h
    have a : j ≠ f r := fun e => h (f.symm_apply_eq.mpr e)
    simp [row,a]

#print axioms missing
#print axioms reciprocal
#print axioms common
#print axioms unchanged

abbrev Pair (A : Type) := Σ _ : Perm A, A
def flip (p : Pair A) : Pair A := ⟨change s p.1 p.2, p.1.symm s⟩

theorem reverse (p : Pair A) : flip s (flip s p) = p := by
  simp only [flip, twice, newSink]

variable [Fintype A] (colour : A → Bool) (Q : Perm A → Finset (A ⊕ A))

def options (f : Perm A) : Finset A :=
  univ.filter (fun r => colour r ≠ colour (f.symm s))

/-- Q gives the row supports of the blank paths. The only
incompatibility hypothesis is for the particular common table.
No agreement of names within a colour is needed. -/
theorem bound (n d : ℕ)
    (balance : ∀ b, (univ.filter (fun i => colour i = b)).card = n)
    (small : ∀ f, (Q f).card ≤ d)
    (conflict : ∀ f : Perm A, ∀ r, colour r ≠ colour (f.symm s) →
      (∀ z ∈ Q f, row s s f z = row s (f r) f z) →
      (∀ z ∈ Q (change s f r), row s s (change s f r) z = row s (f r) f z) →
      False) :
    n ≤ 2*d := by
  let all : Finset (Pair A) := univ.sigma (options s colour)
  let paid : Finset (Pair A) := univ.sigma fun f => (Q f).image (key f)
  have cover : all ⊆ paid ∪ paid.image (flip s) := by
    rintro ⟨f,r⟩ hp
    have h := (mem_filter.mp (mem_sigma.mp hp).2).2
    apply mem_union.mpr
    by_cases mark : r ∈ (Q f).image (key f)
    · exact Or.inl (mem_sigma.mpr ⟨mem_univ _, mark⟩)
    right
    refine mem_image.mpr ⟨flip s ⟨f,r⟩, ?_, reverse s ⟨f,r⟩⟩
    refine mem_sigma.mpr ⟨mem_univ _, ?_⟩
    change f.symm s ∈ (Q (change s f r)).image (key (change s f r))
    by_contra other
    apply conflict f r h
    · exact fun z hz => unchanged s f r z (fun eq => mark (mem_image.mpr ⟨z,hz,eq⟩))
    · intro z hz
      have keep := unchanged s (change s f r) (f.symm s) z
        (fun eq => other (mem_image.mpr ⟨z,hz,eq⟩))
      rwa [out, common] at keep
  let count := (univ : Finset (Perm A)).card
  have sizeAll : all.card = count*n := by
    have per (f : Perm A) : (options s colour f).card = n := by
      have eq : options s colour f = univ.filter (fun i => colour i = !(colour (f.symm s))) := by
        ext i
        simp only [options,mem_filter,mem_univ,true_and]
        cases colour i <;> cases colour (f.symm s) <;> decide
      rw [eq, balance]
    unfold all count
    rw [card_sigma, sum_congr rfl (fun f _ => per f), sum_const, Nat.nsmul_eq_mul]
  have sizePaid : paid.card ≤ count*d := by
    unfold paid count
    rw [card_sigma]
    exact sum_le_card_nsmul _ _ d (fun f _ => card_image_le.trans (small f))
  have total : all.card ≤ count * (d+d) := by
    rw [Nat.mul_add]
    exact (card_le_card cover).trans ((card_union_le _ _).trans
      (Nat.add_le_add sizePaid (card_image_le.trans sizePaid)))
  rw [sizeAll] at total
  have pos : 0 < count := card_pos.mpr ⟨Equiv.refl A,mem_univ _⟩
  rw [Nat.two_mul]
  exact Nat.le_of_mul_le_mul_left total pos

#print axioms reverse
#print axioms bound

end
end Opposite

/- A stronger timing test. The NP answer can select either of two
generators. Only the selected generator must be correct. -/
namespace Guarded
open Finset
variable {Z : Type} [DecidableEq Z]

theorem spareTwo (pool a b : Finset Z) (h : a.card+b.card < pool.card) :
    ∃ j ∈ pool, j ∉ a ∧ j ∉ b := by
  obtain ⟨j,hj,hn⟩ := exists_mem_not_mem_of_card_lt_card
    ((card_union_le a b).trans_lt h)
  exact ⟨j,hj,mt (fun t => mem_union_left b t) hn,mt (fun t => mem_union_right a t) hn⟩

theorem spareThree (pool a b c : Finset Z) (h : a.card+b.card+c.card < pool.card) :
    ∃ j ∈ pool, j ∉ a ∧ j ∉ b ∧ j ∉ c := by
  obtain ⟨j,hj,hab,hc⟩ := spareTwo pool (a ∪ b) c
    ((Nat.add_le_add_right (card_union_le a b) _).trans_lt h)
  exact ⟨j,hj,mt (fun t => mem_union_left b t) hab,mt (fun t => mem_union_right a t) hab,hc⟩

/-- Freeze a yes output on the selected control even if only the no
branch will prove reachable. Its Y support can depend on the X slot. -/
theorem unmarked (X Y xs : Finset Z) (s q : ℕ) (d v : Bool)
    (xRoom : xs.card < X.card) (yRoom : s+q < Y.card)
    (hit : Z → Prop) (later : Z → Bool → Z → Prop)
    (noPath : ∀ l ∈ X, l ∉ xs → ¬hit l → d = v)
    (yesPath : ∀ l ∈ X, ∃ (b : Bool) (U : Finset Z), U.card ≤ s ∧
       ∀ z, ∀ j ∈ Y, j ∉ U → later l z j → b = z)
    (kept : ∀ l ∈ X, hit l → ∃ F : Finset Z, F.card ≤ q ∧
       ∀ z, ∀ j ∈ Y, j ∉ F → later l z j) :
    (∀ l ∈ X, ¬hit l) ∧ d = v := by
  have never (l) (hl : l ∈ X) : ¬hit l := by
    intro yes
    obtain ⟨b,U,hU,post⟩ := yesPath l hl
    obtain ⟨F,hF,replay⟩ := kept l hl yes
    obtain ⟨j,hj,nU,nF⟩ := spareTwo Y U F (by omega)
    have bad := post (!b) j hj nU (replay (!b) j hj nF)
    cases b <;> contradiction
  obtain ⟨l,hl,hx⟩ := exists_mem_not_mem_of_card_lt_card xRoom
  exact ⟨never,noPath l hl hx (never l hl)⟩

/-- For one fixed choice of eligible name on the common graph,
the first two replay premises are for no paths and the last for yes. -/
theorem punctured (X Y x₀ x₁ x₂ y₀ y₁ y₂ : Finset Z)
    (d₀ d₁ b : Bool) (ne : d₀ ≠ d₁)
    (xRoom : x₀.card+x₁.card+x₂.card < X.card)
    (yRoom : y₀.card+y₁.card+y₂.card < Y.card)
    (hit : Z → Bool → Z → Prop)
    (left : ∀ l ∈ X, l ∉ x₀ → ∀ z, ∀ j ∈ Y, j ∉ y₀ → ¬hit l z j → d₀ = z)
    (right : ∀ l ∈ X, l ∉ x₁ → ∀ z, ∀ j ∈ Y, j ∉ y₁ → ¬hit l z j → d₁ = z)
    (other : ∀ l ∈ X, l ∉ x₂ → ∀ z, ∀ j ∈ Y, j ∉ y₂ → hit l z j → b = z) :
    False := by
  obtain ⟨l,hl,a,c,e⟩ := spareThree X x₀ x₁ x₂ xRoom
  obtain ⟨j,hj,u,v,w⟩ := spareThree Y y₀ y₁ y₂ yRoom
  by_cases h : hit l (!b) j
  · have bad := other l hl e _ j hj w h
    cases b <;> contradiction
  · exact ne ((left l hl a _ j hj u h).trans (right l hl c _ j hj v h).symm)

#print axioms unmarked
#print axioms punctured
end Guarded
