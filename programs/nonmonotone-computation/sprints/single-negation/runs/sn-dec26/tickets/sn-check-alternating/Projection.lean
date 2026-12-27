import Outer

/- Uses only the two files from the assigned revision. The right image
   below is already evaluated on the complemented raw tuple. -/
namespace ProjectionCheck
open Alternating
open scoped Classical

variable {n k r m a b c d : Nat} {K X Y : Type}

def prepend {n : Nat} (v : Prop) (x : Word (Fin n)) : Word (Fin (n+1)) :=
  Fin.cases (motive := fun _ => Prop) v x

def words : (n : Nat) → List (Word (Fin n))
  | 0 => [bot (Fin 0)]
  | n+1 => (words n).map (prepend False) ++ (words n).map (prepend True)

theorem wordsLength (n : Nat) : (words n).length = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [words, ih, Nat.pow_succ, Nat.mul_two]

theorem wordsFull {n : Nat} (x : Word (Fin n)) : x ∈ words n := by
  induction n with
  | zero =>
    have eq : x = bot (Fin 0) := funext fun i => Fin.elim0 i
    simp [words, eq]
  | succ n ih =>
    have eq : prepend (x 0) (fun j => x j.succ) = x := by
      funext i
      cases i using Fin.cases <;> simp [prepend]
    have mem := ih (fun j => x j.succ)
    rw [words, List.mem_append]
    by_cases val : x 0
    · right
      exact List.mem_map.mpr ⟨_,mem, by simpa only [val] using eq⟩
    · left
      exact List.mem_map.mpr ⟨_,mem, by simpa only [val, not_true_eq_false] using eq⟩

theorem allLabels (i : Fin m) : i ∈ List.finRange m := by
  have b : i.val < (List.finRange m).length := by simp
  have h := List.getElem_mem b
  rw [List.getElem_finRange] at h
  exact h

theorem distinctLabels (m : Nat) : (List.finRange m).Nodup := by
  apply List.pairwise_iff_getElem.mpr
  intro i j hi hj lt
  rw [List.getElem_finRange, List.getElem_finRange]
  intro eq
  have : i = j := congrArg Fin.val eq
  omega

def up (f : Gate K) := ∀ x y, sub x y → f x → f y
def both (f : Gate K) := ∃ x y, ¬f x ∧ f y

theorem ends {f : Gate K} (inc : up f) (live : both f) :
    ¬f (bot K) ∧ f (top K) := by
  obtain ⟨x,y,hx,hy⟩ := live
  exact ⟨fun h => hx (inc _ _ (fun _ p => False.elim p) h),
    inc _ _ (fun _ _ => trivial) hy⟩

abbrev Block (K : Type) (n : Nat) := K → Word (Fin n)

def raw (K : Type) (n : Nat) : Pool (Block K n) :=
  fun h => (∃ v : Prop, h = fun _ => v) ∨ ∃ j i, h = fun x => x j i

-- Use separate caps c, implied by a joint cap. V is evaluated by
-- dualizing on the left bank, so only the right coverage data is used.
structure System (m a b c d : Nat) (A : Pool X) (g : Wire X) where
  P : X → Word (Fin m)
  rightImage : X → Word (Fin m)
  U : Gate (Fin m)
  V : Gate (Fin m)
  length : a + b + 1 + d = m
  spec : Proofs (List.finRange m) U V a b P rightImage g
  paid : Bank A c P
  leftCost : Cost (inputs (Fin m)) c U
  rightCost : Cost (inputs (Fin m)) c V

theorem lengthOK {A : Pool X} {g : Wire X} (s : System m a b c d A g) :
    a+b+1+d = (List.finRange m).length := s.length.trans List.length_finRange.symm

def pull {A : Pool X} {E : Pool Y} {g : Wire X} (s : System m a b c d A g)
    (ρ : Y → X) (base : ∀ p, A p → E (fun y => p (ρ y))) :
    System m a b c d E (fun y => g (ρ y)) where
  P y := s.P (ρ y)
  rightImage y := s.rightImage (ρ y)
  U := s.U
  V := s.V
  length := s.length
  spec := ⟨fun y => s.spec.disjoint (ρ y), s.spec.cross, fun y => s.spec.pos (ρ y),
    fun y => s.spec.neg (ρ y)⟩
  paid := by
    obtain ⟨j,B,bound,seq,bits⟩ := s.paid
    obtain ⟨D,steps,haveBits⟩ := transfer seq (Build.start (A := E))
      (fun p y => p (ρ y)) (fun op _ _ => ⟨op,rfl⟩) base
    exact ⟨_,D,by omega,steps,fun i => haveBits _ (bits i)⟩
  leftCost := s.leftCost
  rightCost := s.rightCost

theorem tripleBound {f : Gate (Fin n)} (inc : up f) (live : both f)
    (s : System m a b c d (triple (Fin n)) (alt f)) :
    Cost (inputs (Fin n)) (2*c+2^d) f :=
  alternating (ends inc live).1 (ends inc live).2 s.spec allLabels
    (lengthOK s) s.paid s.leftCost s.rightCost

def grid (r : Nat) (f : Gate (Fin n)) (x : Block (Fin r × Fin r) n) :=
  ∃ i, ∀ j, f (x (i,j))

def rows (i j : Fin r) (t : Tri (Fin n)) : Block (Fin r × Fin r) n :=
  fun p => if p.1 = i then (if p.2 = i then t.1 else top _)
           else if p.1 = j then (if p.2 = i then t.2.1
                 else if p.2 = j then t.2.2 else top _)
           else bot _

theorem gridRows {f : Gate (Fin n)} (inc : up f) (live : both f)
    {i j : Fin r} (ne : i ≠ j) :
    (fun t => grid r f (rows i j t)) = alt f := by
  obtain ⟨zero,one⟩ := ends inc live
  funext t
  apply propext
  constructor
  · rintro ⟨v,yes⟩
    by_cases hi : v = i
    · exact Or.inl (by simpa [rows,hi] using yes i)
    by_cases hj : v = j
    · exact Or.inr ⟨by simpa [rows,hj,Ne.symm ne] using yes i,
                    by simpa [rows,hj,Ne.symm ne] using yes j⟩
    exact False.elim (zero (by simpa [rows,hi,hj] using yes i))
  · rintro (h | ⟨h,h'⟩)
    · refine ⟨i,?_⟩
      intro u
      by_cases e : u = i <;> simp [rows,e,h,one]
    · refine ⟨j,?_⟩
      intro u
      by_cases e : u = i
      · simp [rows,e,Ne.symm ne,h]
      by_cases l : u = j <;> simp [rows,e,l,Ne.symm ne,h,h',one]

theorem gridBound {f : Gate (Fin n)} (inc : up f) (live : both f) (hr : 2 ≤ r)
    (s : System m a b c d (raw (Fin r × Fin r) n) (grid r f)) :
    Cost (inputs (Fin n)) (2*c+2^d) f := by
  let i : Fin r := ⟨0,by omega⟩
  let j : Fin r := ⟨1,by omega⟩
  have ne : i ≠ j := by intro h; have : (0:Nat) = 1 := congrArg Fin.val h; omega
  have base : ∀ p, raw (Fin r × Fin r) n p → triple (Fin n) (fun t => p (rows i j t)) := by
    rintro p (⟨v,rfl⟩ | ⟨u,v,rfl⟩)
    · exact Or.inl ⟨_,rfl⟩
    by_cases a : u.1 = i
    · by_cases b : u.2 = i
      · exact Or.inr ⟨v, Or.inl (by simp [rows,a,b])⟩
      exact Or.inl ⟨True, by simp [rows,a,b,top]⟩
    by_cases b : u.1 = j
    · by_cases e : u.2 = i
      · exact Or.inr ⟨v, Or.inr (Or.inl (by simp [rows,a,b,e,Ne.symm ne]))⟩
      by_cases l : u.2 = j
      · exact Or.inr ⟨v, Or.inr (Or.inr (by simp [rows,a,b,e,l,Ne.symm ne]))⟩
      exact Or.inl ⟨True, by simp [rows,a,b,e,l,top]⟩
    exact Or.inl ⟨False, by simp [rows,a,b,bot]⟩
  have h := pull s (rows i j) base
  rw [gridRows inc live ne] at h
  exact tripleBound inc live h

def conjunction (G : Gate K) := ∃ S, ∀ v, G v ↔ sub S v
def disjunction (G : Gate K) := ∃ S : Word K, ∀ v, G v ↔ ∃ i, S i ∧ v i
def single (i : K) : Word K := fun j => j = i

-- Check a candidate against a list, allowing only smaller replacements.
theorem minimize (G : Gate K) (z : Word K) (hit : G z) (xs : List (Word K)) :
    ∃ T, G T ∧ sub T z ∧ ∀ u ∈ xs, G u → sub u T → sub T u := by
  induction xs with
  | nil => exact ⟨z,hit,fun _ => id,by simp⟩
  | cons v vs ih =>
    obtain ⟨T,yes,le,h⟩ := ih
    by_cases lower : G v ∧ sub v T
    · refine ⟨v,lower.1,fun i h' => le i (lower.2 i h'),?_⟩
      intro u mem hu uv
      rcases List.mem_cons.mp mem with rfl | m'
      · exact fun _ => id
      have ut : sub u T := fun i a => lower.2 i (uv i a)
      exact fun i a => h u m' hu ut i (lower.2 i a)
    · refine ⟨T,yes,le,?_⟩
      intro u mem hu ut
      exact h u ((List.mem_cons.mp mem).resolve_left (by
        intro eq
        subst u
        exact lower ⟨hu,ut⟩)) hu ut

-- Lack of an OR gives a true word with no true singleton in it.
-- Lack of an AND supplies a true word omitting one chosen position.
theorem choosePoint {G : Gate (Fin k)} (inc : up G)
    (na : ¬conjunction G) (no : ¬disjunction G) :
    ∃ T i, G T ∧ T i ∧ ¬G (single i) ∧
      (∀ u, G u → sub u T → sub T u) ∧ (∃ v, G v ∧ ¬v i) := by
  have someSet : ∃ z, G z ∧ ∀ j, z j → ¬G (single j) := by
    apply Classical.byContradiction
    intro missing
    apply no
    refine ⟨fun j => G (single j), ?_⟩
    intro z
    constructor
    · intro yes
      apply Classical.byContradiction
      intro none
      exact missing ⟨z,yes,fun i hi gi => none ⟨i,gi,hi⟩⟩
    · rintro ⟨i,gi,zi⟩
      exact inc _ _ (by intro j hj; change j = i at hj; exact hj.symm ▸ zi) gi
  obtain ⟨z,hz,bad⟩ := someSet
  obtain ⟨T,ht,tz,minT⟩ := minimize G z hz (words k)
  have other : ∃ i, T i ∧ ∃ v, G v ∧ ¬v i := by
    apply Classical.byContradiction
    intro fail
    apply na
    refine ⟨T,fun v => ⟨?_,fun le => inc T v le ht⟩⟩
    intro hv i hi
    exact Classical.byContradiction fun nv => fail ⟨i,hi,v,hv,nv⟩
  obtain ⟨i,hi,v,hv,vi⟩ := other
  exact ⟨T,i,ht,hi,bad i (tz i hi),fun u => minT u (wordsFull u),v,hv,vi⟩

noncomputable def group (T : Word (Fin k)) (i : Fin k)
    (t : Tri (Fin n)) : Block (Fin k) n :=
  fun j => if j = i then t.2.2 else if T j then t.2.1 else t.1

theorem groupRaw (T : Word (Fin k)) (i : Fin k) :
    ∀ p, raw (Fin k) n p → triple (Fin n) (fun t => p (group T i t)) := by
  rintro p (⟨v,rfl⟩ | ⟨j,l,rfl⟩)
  · exact Or.inl ⟨_,rfl⟩
  by_cases e : j = i
  · exact Or.inr ⟨l, Or.inr (Or.inr (by simp [group,e]))⟩
  by_cases h : T j
  · exact Or.inr ⟨l, Or.inr (Or.inl (by simp [group,e,h]))⟩
  exact Or.inr ⟨l, Or.inl (by simp [group,e,h])⟩

def composed (G : Gate K) (f : Gate (Fin n)) (x : Block K n) :=
  G (fun j => f (x j))

theorem outerBound {f : Gate (Fin n)} (inc : up f) (live : both f)
    {G : Gate (Fin k)} (mono : up G) (na : ¬conjunction G) (no : ¬disjunction G)
    (s : System m a b c d (raw (Fin k) n) (composed G f)) :
    Cost (inputs (Fin n)) (max (c+2^d) ((2*n+1)*(2*c+1))) f := by
  obtain ⟨zero,one⟩ := ends inc live
  obtain ⟨T,i,gt,ti,small,minimal,v,gv,vi⟩ := choosePoint mono na no
  let g : Wire (Tri (Fin n)) := fun t => composed G f (group T i t)
  have useT : ∀ w y z, f y → f z → g (w,y,z) := by
    intro w y z hy hz
    refine mono T _ ?_ gt
    intro j hj
    by_cases e : j = i <;> simp [group,e,hj,hy,hz]
  have middle : ∀ w y z, ¬f w → f y → (g (w,y,z) ↔ f z) := by
    intro w y z hw hy
    refine ⟨?_,useT w y z hy⟩
    intro yes
    let U := fun j => f (group T i (w,y,z) j)
    have ut : sub U T := by
      intro j h
      by_cases e : j = i
      · exact e.symm ▸ ti
      by_cases tj : T j
      · exact tj
      exact False.elim (hw (by simpa [U,group,e,tj] using h))
    simpa [U,group] using minimal U yes ut i ti
  have start : ∀ x y, f y → (g (x,y,bot _) ↔ f x) := by
    intro x y hy
    constructor
    · intro h
      exact Classical.byContradiction fun hx => zero ((middle x y _ hx hy).mp h)
    · intro hx
      refine mono v _ ?_ gv
      intro j hj
      have e : j ≠ i := fun eq => vi (eq ▸ hj)
      by_cases tj : T j <;> simp [group,e,tj,hx,hy]
  have finish : ∀ w y, ¬f w → (g (w,y,top _) ↔ f y) := by
    intro w y hw
    refine ⟨?_,fun hy => useT w y _ hy one⟩
    intro yes
    apply Classical.byContradiction
    intro hy
    apply small
    refine mono (fun j => f (group T i (w,y,top _) j)) _ ?_ yes
    intro j hj
    by_cases e : j = i
    · exact e
    by_cases tj : T j <;> simp [group,e,tj,hw,hy] at hj
  have t := pull s (group T i) (groupRaw T i)
  exact grouped (words n) wordsFull (by simp [wordsLength]) middle start finish
    t.spec allLabels (lengthOK t) t.paid t.leftCost t.rightCost

#print axioms distinctLabels
#print axioms tripleBound
#print axioms gridBound
#print axioms choosePoint
#print axioms outerBound
end ProjectionCheck
