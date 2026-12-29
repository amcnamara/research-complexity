import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Fix gamma, alpha, signs and the other system. The second list still
depends on first replies, including those on the middle table beta. -/
namespace Project
open Finset
open scoped Classical
noncomputable section

inductive Test (B A : Type)
| fixed (v : Bool)
| row (b : B) (mask : A → Bool)

structure Prefix (B A : Type) where
  first : List (Test B A)
  second : List Bool → List (Test B A)

variable {B A : Type} (p : Prefix B A)
variable (f g : B → A)

def eval : Test B A → Bool
| .fixed v => v
| .row b mask => mask (f b)

def replies (l : List (Test B A)) := l.map (eval f)
def lists := p.first ++ p.second (replies f p.first)
def obs := (replies f p.first, replies f (p.second (replies f p.first)))

theorem agrees {l : List (Test B A)} (h : replies g l = replies f l)
    {q : Test B A} (m : q ∈ l) : eval g q = eval f q := by
  induction l with
  | nil => contradiction
  | cons a l ih =>
    obtain ⟨eq, rest⟩ := List.cons.inj h
    rcases List.mem_cons.mp m with rfl|m
    · exact eq
    · exact ih rest m

theorem allTests : obs p g = obs p f ↔
    ∀ q ∈ lists p f, eval g q = eval f q := by
  constructor
  · intro h q hq
    have e := congrArg Prod.fst h
    change replies g p.first = replies f p.first at e
    have d := congrArg Prod.snd h
    change replies g (p.second (replies g p.first)) =
      replies f (p.second (replies f p.first)) at d
    rw [e] at d
    rcases List.mem_append.mp hq with a|b
    · exact agrees f g e a
    · exact agrees f g d b
  · intro h
    have e : replies g p.first = replies f p.first :=
      List.map_congr_left fun q m => h q (List.mem_append_left _ m)
    unfold obs
    rw [e]
    exact Prod.ext rfl (List.map_congr_left fun q m => h q (List.mem_append_right _ m))

variable [Fintype A]
def cell (b : B) := univ.filter (fun z =>
  ∀ mask, Test.row b mask ∈ lists p f → mask z = mask (f b))

theorem rectangular : obs p g = obs p f ↔ ∀ b, g b ∈ cell p f b := by
  rw [allTests]
  constructor
  · intro h b
    exact mem_filter.mpr ⟨mem_univ _, fun mask hm => h (.row b mask) hm⟩
  · intro h q hq
    cases q with
    | fixed => rfl
    | row b mask => exact (mem_filter.mp (h b)).2 mask hq

theorem sameCells (h : obs p g = obs p f) : cell p g = cell p f := by
  have tests := (allTests p f g).mp h
  have e : lists p g = lists p f := by
    unfold lists
    rw [show replies g p.first = replies f p.first from congrArg Prod.fst h]
  funext b
  ext z
  simp only [cell, e, mem_filter, mem_univ, true_and]
  have mask (q : A → Bool) (m : Test.row b q ∈ lists p f) :
      q (g b) = q (f b) := tests (.row b q) m
  exact ⟨fun u q m => (u q m).trans (mask q m), fun u q m => (u q m).trans (mask q m).symm⟩

theorem third {T : Type} (last : List Bool × List Bool → T)
    (h : cell p g = cell p f) : last (obs p g) = last (obs p f) := by
  apply congrArg last
  apply (rectangular p f g).mpr
  rw [← h]
  exact (rectangular p g g).mp rfl

variable [Fintype B]
def fiber := univ.filter (fun g => obs p g = obs p f)

theorem exactFiber : fiber p f = Fintype.piFinset (cell p f) := by
  ext g
  simp [fiber, Fintype.mem_piFinset, rectangular]

def subsetFiber (allowed : (B → A) → Prop) :=
  (fiber p f).filter allowed

def restricted (J : Finset B) (K : Finset A) (b : B) :=
  if b ∈ J then cell p f b ∩ K else cell p f b

theorem restrictedCount (J : Finset B) (K : Finset A)
    (allowed : (B → A) → Prop) (maps : ∀ g, allowed g → ∀ b ∈ J, g b ∈ K) :
    (subsetFiber p f allowed).card ≤ ∏ b, (restricted p f J K b).card := by
  rw [← Fintype.card_piFinset]
  apply card_le_card
  intro g hg
  obtain ⟨h, ok⟩ := mem_filter.mp hg
  have mem := (Fintype.mem_piFinset.mp (exactFiber p f ▸ h :
    g ∈ Fintype.piFinset (cell p f)))
  apply Fintype.mem_piFinset.mpr
  intro b
  unfold restricted
  split
  next hb => exact mem_inter.mpr ⟨mem b, maps g ok b hb⟩
  next => exact mem b

/-- Cross multiplication of the cell product in (4). The allowed tables
may also be required to be injective and to realize a single cycle. -/
theorem projected (J : Finset B) (K : Finset A)
    (allowed : (B → A) → Prop) (maps : ∀ g, allowed g → ∀ b ∈ J, g b ∈ K) :
    (subsetFiber p f allowed).card * (∏ b ∈ J, (cell p f b).card) ≤
    (fiber p f).card * (∏ b ∈ J, (cell p f b ∩ K).card) := by
  refine (Nat.mul_le_mul_right _ (restrictedCount p f J K allowed maps)).trans_eq ?_
  rw [exactFiber, Fintype.card_piFinset,
      ← prod_mul_prod_compl J (fun b => (restricted p f J K b).card),
      ← prod_mul_prod_compl J (fun b => (cell p f b).card)]
  have inside : (∏ b ∈ J, (restricted p f J K b).card) =
      ∏ b ∈ J, (cell p f b ∩ K).card := by
    apply prod_congr rfl
    intro b hb
    simp [restricted, hb]
  have outside : (∏ b ∈ Jᶜ, (restricted p f J K b).card) =
      ∏ b ∈ Jᶜ, (cell p f b).card := by
    apply prod_congr rfl
    intro b hb
    simp [restricted, mem_compl.mp hb]
  rw [inside, outside]
  ac_rfl

theorem composition {I Z : Type} (gamma : I → B) (alpha : A → Z) (live : Z → Prop)
    (allowed : (B → A) → Prop) (ok : ∀ g, allowed g → ∀ i, live (alpha (g (gamma i)))) :
    let J := univ.filter (fun b => ∃ i, gamma i = b)
    let K := univ.filter (fun a => live (alpha a))
    (subsetFiber p f allowed).card * (∏ b ∈ J, (cell p f b).card) ≤
    (fiber p f).card * (∏ b ∈ J, (cell p f b ∩ K).card) := by
  intro J K
  apply projected
  intro g good b hb
  obtain ⟨i, rfl⟩ := (mem_filter.mp hb).2
  exact mem_filter.mpr ⟨mem_univ _, ok g good i⟩

#print axioms rectangular
#print axioms sameCells
#print axioms third
#print axioms exactFiber
#print axioms projected
#print axioms composition
end
end Project
