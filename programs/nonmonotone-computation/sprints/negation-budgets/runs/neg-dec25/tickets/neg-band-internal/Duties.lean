import Std

/- Pairs of positive replies and the recurrence (18). The accumulator may
   be a bit, a vector of bits or any state with a specified transition. -/
namespace PairedDuties
variable {I S : Type}
abbrev Offers (I : Type) := I → Bool → Prop

def incl (h k : Offers I) := ∀ i a, h i a → k i a

/-- Accept with an empty assignment exactly at the required initial state. -/
def run (step : I → Bool → S → S) (init : S) (h : Offers I) :
    List I → S → Prop
  | [], b => b = init
  | i::is, b =>
    (h i false ∧ run step init h is (step i false b)) ∨
    (h i true ∧ run step init h is (step i true b))

/-- One string makes all choices jointly. Step subtracts the chosen
    contribution from the target. For binary parity this is XOR. -/
def valid (step : I → Bool → S → S) (init : S) (h : Offers I) :
    List I → S → List Bool → Prop
  | [], b, [] => b = init
  | i::is, b, a::as => h i a ∧ valid step init h is (step i a b) as
  | _, _, _ => False

variable (step : I → Bool → S → S) (init : S)

theorem exactRun (h : Offers I) (is : List I) (b : S) :
    run step init h is b ↔ ∃ as, valid step init h is b as := by
  induction is generalizing b with
  | nil =>
    constructor
    · exact fun yes => ⟨[],yes⟩
    · rintro ⟨(_|_),yes⟩
      · exact yes
      · exact False.elim yes
  | cons i is ih =>
    constructor
    · rw [run]
      rintro (⟨pos,tail⟩|⟨pos,tail⟩)
      · obtain ⟨as,ok⟩ := (ih _).mp tail
        exact ⟨false::as,pos,ok⟩
      · obtain ⟨as,ok⟩ := (ih _).mp tail
        exact ⟨true::as,pos,ok⟩
    · rintro ⟨(_|⟨a,as⟩),yes⟩
      · exact False.elim yes
      · rw [valid] at yes
        cases a
        · exact Or.inl ⟨yes.1, (ih _).mpr ⟨as,yes.2⟩⟩
        · exact Or.inr ⟨yes.1, (ih _).mpr ⟨as,yes.2⟩⟩

theorem positive {h k : Offers I} (sub : incl h k) (is : List I) (b : S) :
    run step init h is b → run step init k is b := by
  induction is generalizing b with
  | nil => exact id
  | cons i is ih =>
    rw [run, run]
    exact fun t => t.imp (And.imp (sub i false) (ih _)) (And.imp (sub i true) (ih _))

/-- Each side has its own universal quantification over possible replies.
    The two domains are represented by separate types. -/
theorem robust {X Y : Type} (L : X → Offers I) (R : Y → Offers I)
    (is : List I) (b : S) :
    ((∀ x h, incl (L x) h → run step init h is b) ∧
     (∀ y h, incl h (R y) → ¬ run step init h is b)) ↔
    ((∀ x, ∃ as, valid step init (L x) is b as) ∧
     (∀ y as, ¬ valid step init (R y) is b as)) := by
  constructor
  · rintro ⟨yes,no⟩
    constructor
    · intro x
      exact (exactRun step init _ is b).mp (yes x _ (fun _ _ => id))
    · intro y as ok
      exact no y _ (fun _ _ => id) ((exactRun step init _ is b).mpr ⟨as,ok⟩)
  · rintro ⟨yes,no⟩
    constructor
    · intro x h sub
      exact positive step init sub is b ((exactRun step init _ is b).mpr (yes x))
    · intro y h sub passed
      obtain ⟨as,ok⟩ := (exactRun step init _ is b).mp (positive step init sub is b passed)
      exact no y as ok

/-- With every block present, failure to attain a parity forces all
    offers to be singleton and their sum to be the other parity. -/
def forced (h : Offers I) (i : I) (a : Bool) := h i a ∧ ¬ h i (!a)

def singletonSum (h : Offers I) : List I → Bool → Prop
  | [], b => b = false
  | i::is, b => ∃ a, forced h i a ∧ singletonSum h is (b ^^ a)

def bitStep (_i : I) (a b : Bool) := b ^^ a

def present (h : Offers I) (is : List I) := ∀ i ∈ is, ∃ a, h i a

theorem whole (h : Offers I) (is : List I) (b : Bool)
    (all : present h is) :
    ¬ run bitStep false h is b ↔ singletonSum h is (!b) := by
  induction is generalizing b with
  | nil => cases b <;> simp [singletonSum, run]
  | cons i is ih =>
    have tail : present h is := fun j hj => all j (List.mem_cons_of_mem _ hj)
    have here := all i (List.mem_cons_self ..)
    have haveTail : ∃ t, run bitStep false h is t := by
      clear ih all here
      induction is with
      | nil => exact ⟨false,rfl⟩
      | cons j js hj =>
        obtain ⟨a,ha⟩ := tail j (List.mem_cons_self ..)
        obtain ⟨t,ht⟩ := hj (fun m hm => tail m (List.mem_cons_of_mem _ hm))
        refine ⟨t ^^ a, ?_⟩
        cases a <;> cases t <;> simp [run, bitStep, ha, ht]
    rw [run, singletonSum]
    have left := ih b tail
    have right := ih (!b) tail
    cases b <;> by_cases lo : h i false <;> by_cases hi : h i true <;>
      simp [bitStep, forced, Bool.exists_bool, lo, hi] at here haveTail left right ⊢ <;>
      first | assumption | exact haveTail.resolve_left | exact haveTail.resolve_right

#print axioms exactRun
#print axioms robust
#print axioms whole
end PairedDuties
