import Merges

/-! Instantiate the lower bounds with three tables per block, seven address
triples per parity, and five clauses. No assumption of respecting a supplied
refutation, or of disjoint or nested child rectangles. -/

namespace Five

open Forced
open Forced.Cover

abbrev Row := Fin 7
abbrev Clause := Fin 5
abbrev Tables (I : Type) := I → R → R → Bool
abbrev Bits := Bool × Bool × Bool

/-- true denotes the odd domain. Row numbers 0,1,2 in the even domain
give the three rows of the obstructing array. -/
def point (odd : Bool) (r : Row) : R × R × R :=
  match r with
  | 0 => if odd then (1,0,0) else (0,0,0)
  | 1 => (2,0,0)
  | 2 => (0,2,0)
  | 3 => if odd then (0,1,0) else (0,1,1)
  | 4 => if odd then (0,0,1) else (1,0,1)
  | 5 => if odd then (1,1,1) else (1,1,0)
  | 6 => (1,1,2)

/-- 000, *01, 1*0, 01*, 111, in this order. -/
def fails (c : Clause) (z : Bits) : Bool :=
  let (x,y,w) := z
  match c with
  | 0 => !x && !y && !w
  | 1 => !y && w
  | 2 => x && !w
  | 3 => !x && y
  | 4 => x && y && w

def privateBits : Clause → Bits
  | 0 => (false,false,false)
  | 1 => (false,false,true)
  | 2 => (true,false,false)
  | 3 => (false,true,false)
  | 4 => (true,true,true)

-- Choose one representative per clause and address pattern among the
-- rows agreeing on the clause scope. Points have no collisions.
def rep (odd : Bool) (c : Clause) (r : Row) : Row :=
  if c = 1 ∧ r = 1 then 0
  else if c = 2 ∧ r = 2 then (if odd then 3 else 0)
  else if c = 3 ∧ r = 6 then 5
  else r

def keys (odd : Bool) := Finset.univ.filter (fun k : Clause × Row =>
  rep odd k.1 k.2 = k.2)

set_option maxRecDepth 4000 in
theorem count : ∀ odd, (keys odd).card = 32 := by decide

def read (odd : Bool) (r : Row) (b : R → R → Bool) : Bits :=
  let (x,y,z) := point odd r
  (b 0 x,b 1 y,b 2 z)

def test (odd : Bool) (c : Clause) (r : Row) (same : Bool) (j a : R) : Bool :=
  let (x,y,z) := point odd r
  let (u,v,w) := privateBits c
  let (addr,bit) := if j = 0 then (x,u) else if j = 1 then (y,v) else (z,w)
  if same && a == addr then bit else !bit

lemma own : ∀ odd c r d, fails d (read odd r (test odd c r true)) → d = c := by decide

set_option maxHeartbeats 1500000 in
lemma separate : ∀ odd c r s same,
    fails c (read odd s (test odd c r same)) → same = true ∧ rep odd c s = rep odd c r := by
  decide

variable {I J T : Type}

abbrev Graph (I J T : Type) := Cover (I × Row) (Tables I) J T

def Valid (G : Graph I J T) (odd : Bool) (label : T → Clause) :=
  ∀ t a b, G.mem (.inr t) a b → fails (label t) (read odd a.2 (b a.1))

variable {G : Graph I J T} {odd : Bool} {label : T → Clause}

/-- One physical sink per key. Rows at that sink belong to the right
block and have the prescribed representative for its clause. -/
lemma anchored (ok : Valid G odd label) :
    ∃ f : I × ↥(keys odd) → T, Function.Injective f ∧
      ∀ k a b, G.mem (.inr (f k)) a b →
        k.1 = a.1 ∧ k.2.val = (label (f k),rep odd (label (f k)) a.2) := by
  classical
  let w (k : I × ↥(keys odd)) : Tables I :=
    fun i => test odd k.2.val.1 k.2.val.2 (decide (i = k.1))
  have select : ∀ k : I × ↥(keys odd), ∃ t, G.mem (.inr t) (k.1,k.2.val.2) (w k) :=
    fun _ => G.hit _ _
  choose f hf using select
  have pin (k : I × ↥(keys odd)) a b (mem : G.mem (.inr (f k)) a b) :
      k.1 = a.1 ∧ k.2.val = (label (f k),rep odd (label (f k)) a.2) := by
    have lab : label (f k) = k.2.val.1 := by
      apply own odd _ k.2.val.2
      simpa [w] using ok _ _ _ (hf k)
    have cross := ok _ _ _ (G.cross _ _ _ _ _ (hf k) mem)
    rw [lab] at cross ⊢
    obtain ⟨same,eq⟩ := separate odd k.2.val.1 k.2.val.2 a.2 (decide (a.1 = k.1)) cross
    rw [eq,(Finset.mem_filter.mp k.2.property).2]
    exact ⟨(of_decide_eq_true same).symm,rfl⟩
  refine ⟨f,?_,pin⟩
  intro k l he
  have mem := hf l
  rw [← he] at mem
  obtain ⟨a,b⟩ := pin k _ _ mem
  have eq := (pin l _ _ (hf l)).2
  rw [he] at b
  exact Prod.ext a (Subtype.ext (b.trans eq.symm))


/-- Bob uses one symbol s per block. The three symbols produce the
left, middle and right columns of proof.md. -/
def symbol (s j a : R) : Bool :=
  match j with
  | 0 => decide (a = 0 ∧ s = 2)
  | 1 => decide (a = 2 ∨ (a = 0 ∧ s ≠ 0))
  | 2 => decide (a = 0 ∧ s = 0)

def arm (r : R) : Row := ⟨r.val,by omega⟩

lemma changes : ∀ c : Clause, ∀ r : R, ∃ s,
    ¬ fails c (read false (arm r) (symbol s)) := by decide

set_option maxHeartbeats 1200000 in
lemma linked : ∀ r s d e : R, ∀ c l : Clause,
    key r s = key d e →
    fails c (read false (arm r) (symbol s)) →
    fails l (read false (arm d) (symbol e)) →
    (c,rep false c (arm r)) = (l,rep false l (arm d)) := by decide

def restrict (G : Graph I J T) : Cover (I × R) (I → R) J T where
  root := G.root
  child := G.child
  rank := G.rank
  down := G.down
  incoming := G.incoming
  mem w a b := G.mem w (a.1,arm a.2) (fun j => symbol (b j))
  allPairs _ _ := G.allPairs _ _
  step _ _ _ := G.step _ _ _
  cross _ _ _ _ _ := G.cross _ _ _ _ _

variable [Fintype I] [Fintype J] [Fintype T]

omit [Fintype J] in
theorem terminalBound (ok : Valid G odd label) :
    32 * Fintype.card I ≤ Fintype.card T := by
  obtain ⟨f,hf,_⟩ := anchored ok
  simpa [Fintype.card_prod,count,Nat.mul_comm] using Fintype.card_le_of_injective f hf

theorem oddBound (ok : Valid G true label) :
    64 * Fintype.card I ≤ Fintype.card (J ⊕ T) + 1 := by
  have hs := terminalBound ok
  have he := G.edges
  rw [Fintype.card_sum] at he ⊢
  omega

theorem evenBound (ok : Valid G false label)
    (rect : ∀ w a b a' b', G.mem w a b → G.mem w a' b' → G.mem w a b') :
    65 * Fintype.card I ≤ Fintype.card (J ⊕ T) + 1 := by
  classical
  obtain ⟨f,hf,pin⟩ := anchored ok
  let kept := Finset.univ.image f
  have nk : kept.card = 32 * Fintype.card I := by
    unfold kept
    rw [Finset.card_image_of_injective _ hf,Finset.card_univ]
    simp [Fintype.card_prod,count,Nat.mul_comm]
  have special : (restrict G).Pattern (fun t => t ∉ kept) := by
    constructor
    · exact fun _ _ _ _ _ => rect _ _ _ _ _
    · intro t i r
      obtain ⟨s,hs⟩ := changes (label t) r
      refine ⟨s,?_⟩
      intro b eq mem
      have h : fails (label t) (read false (arm r) (symbol (b i))) := ok t _ _ mem
      exact hs (eq ▸ h)
    · intro t u i r d b c ht hu hm hn eq
      obtain ⟨k,_,rfl⟩ := Finset.mem_image.mp (show t ∈ kept from not_not.mp ht)
      obtain ⟨l,_,rfl⟩ := Finset.mem_image.mp (show u ∈ kept from not_not.mp hu)
      obtain ⟨ik,rk⟩ := pin k _ _ hm
      obtain ⟨il,rl⟩ := pin l _ _ hn
      have same := linked r (b i) d (c i) (label (f k)) (label (f l)) eq
        (ok _ _ _ hm) (ok _ _ _ hn)
      have kl : k = l := Prod.ext (ik.trans il.symm)
        (Subtype.ext (rk.trans (same.trans rl.symm)))
      exact congrArg f kl
  have h := cornerBound (restrict G) kept special
  omega

def deleteAxis (i : R) (a : R × R × R) : R × R :=
  match i with
  | 0 => (a.2.1,a.2.2)
  | 1 => (a.1,a.2.2)
  | 2 => (a.1,a.2.1)

def multiplicity (odd : Bool) (i : R) (xy : R × R) :=
  (Finset.univ.filter (fun r => deleteAxis i (point odd r) = xy)).card

set_option maxHeartbeats 1500000 in
theorem samePairs : ∀ i xy, multiplicity true i xy = multiplicity false i xy := by decide

theorem distinctRows : ∀ odd r s, point odd r = point odd s → r = s := by decide

#print axioms Five.samePairs
#print axioms Five.distinctRows
#print axioms Five.terminalBound
#print axioms Five.oddBound
#print axioms Five.evenBound
end Five
