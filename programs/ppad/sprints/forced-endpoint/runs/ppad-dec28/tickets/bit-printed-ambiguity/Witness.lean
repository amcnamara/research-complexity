import Std

/- Two surviving witnesses per answer against a bounded adaptive tree.
   The digit hypothesis only asks for a large enough fiber after direct
   observations. A successful candidate terminates the tree. -/
namespace TwoWitnesses

abbrev R := Fin 3
variable {W I : Type}
abbrev Label (W : Type) := R → W → Bool
abbrev History (W : Type) := Label W → Option Bool
abbrev Rule (W : Type) := Label W → Bool
abbrev Get (W I : Type) := R → I → W → Bool
abbrev Trace (I : Type) := R → List (I × Bool)
abbrev Pools (W : Type) := R → List W

inductive Tree (W I : Type) : Nat → Nat → Nat → Type where
  | stop {q p v} : Tree W I q p v
  | ask {q p v} (f : Label W) (next : Bool → Tree W I q p v) : Tree W I (q+1) p v
  | readBit {q p v} (i : R) (j : I) (next : Bool → Tree W I q p v) : Tree W I q (p+1) v
  | attempt {q p v} (i : R) (x : W) (no : Tree W I q p v) : Tree W I q p (v+1)

def Miss (get : Get W I) (x : R → W) (r : Rule W) :
    {q p v : Nat} → Tree W I q p v → Prop
  | _, _, _, .stop => True
  | _, _, _, .ask f next => Miss get x r (next (r f))
  | _, _, _, .readBit i j next => Miss get x r (next (get i j (x i)))
  | _, _, _, .attempt i y no => x i ≠ y ∧ Miss get x r no

def Legal (x : R → W) (r : Rule W) := ∀ f, ∃ i, f i (x i) = r f
def Extends (h : History W) (r : Rule W) := ∀ f b, h f = some b → r f = b
def Holds (g : I → W → Bool) (t : List (I × Bool)) (w : W) :=
  ∀ a ∈ t, g a.1 w = a.2

def Fibers (U : List W) (get : Get W I) (P L : Nat) : Prop :=
  ∀ (i : R) (t : List (I × Bool)), t.length ≤ P →
    (∃ w ∈ U, Holds (get i) t w) →
    ∀ ban : List W, ban.length ≤ L → ∃ w ∈ U, Holds (get i) t w ∧ w ∉ ban

def Stable (h : History W) (pool : Pools W) : Prop :=
  ∀ f b, h f = some b → ∀ k : R, ∃ i, i ≠ k ∧ ∀ w ∈ pool i, f i w = b

def total (t : Trace I) := (t 0).length + (t 1).length + (t 2).length

def Ready (U : List W) (get : Get W I) (t : Trace I) (pool : Pools W) (a : Nat) :=
  ∀ i, (pool i).Nodup ∧ pool i ⊆ U ∧
    (∀ w ∈ pool i, Holds (get i) (t i) w) ∧
    U.length ≤ (pool i).length * 2^(a + (t i).length)

-- The elementary list argument is reused from TriplePools.avoid.
theorem avoid {xs ban : List W} (nd : xs.Nodup) (h : ban.length < xs.length) :
    ∃ x ∈ xs, x ∉ ban := by
  classical
  induction xs generalizing ban with
  | nil => simp at h
  | cons x xs ih =>
    by_cases hx : x ∈ ban
    · obtain ⟨off, tail⟩ := List.nodup_cons.mp nd
      have short : (ban.erase x).length < xs.length := by
        rw [List.length_erase_of_mem hx]
        have pos : 0 < ban.length := List.length_pos_of_mem hx
        rw [List.length_cons] at h
        omega
      obtain ⟨y, hy, miss⟩ := ih tail short
      have ne : y ≠ x := fun e => off (e ▸ hy)
      exact ⟨y, List.mem_cons_of_mem _ hy, fun hit => miss ((List.mem_erase_of_ne ne).mpr hit)⟩
    · exact ⟨x, List.mem_cons_self .., hx⟩


theorem half (g : W → Bool) (xs : List W) :
    ∃ (b : Bool) (ys : List W), ys.Sublist xs ∧ xs.length ≤ ys.length * 2 ∧
      ∀ w ∈ ys, g w = b := by
  let cut (b : Bool) (zs : List W) := zs.filter (fun w => g w == b)
  have count : (cut false xs).length + (cut true xs).length = xs.length := by
    induction xs with
    | nil => rfl
    | cons x xs ih =>
      unfold cut at *
      simp at ih
      cases e : g x <;> simp [List.filter_cons, e] <;> omega
  obtain ⟨b,hb⟩ : ∃ b, xs.length ≤ (cut b xs).length * 2 := by
    by_cases h : xs.length ≤ (cut true xs).length * 2
    · exact ⟨true,h⟩
    · exact ⟨false,by omega⟩
  refine ⟨b,cut b xs,List.filter_sublist,hb,?_⟩
  intro w hw
  exact beq_iff_eq.mp (List.mem_filter.mp hw).2

theorem doubling {s a t u : Nat} (h : s ≤ t * 2^a) (cut : t ≤ u*2) :
    s ≤ u * 2^(a+1) := by
  have lim := Nat.mul_le_mul_right (2^a) cut
  rw [Nat.mul_assoc, Nat.mul_comm 2, ← Nat.pow_succ] at lim
  exact Nat.le_trans h lim

theorem casesR (i : R) : i = 0 ∨ i = 1 ∨ i = 2 := by
  exact (by decide : ∀ z : Fin 3, z = 0 ∨ z = 1 ∨ z = 2) i

theorem omitOne (v : R → Bool) :
    ∃ b, ∀ k : R, ∃ i, i ≠ k ∧ v i = b := by
  have pair : ∀ a b : R, a ≠ b → v a = v b → ∃ y, ∀ k : R, ∃ i, i ≠ k ∧ v i = y := by
    intro a b ne eq
    refine ⟨v a, fun k => ?_⟩
    by_cases e : a = k
    · subst k; exact ⟨b,Ne.symm ne,eq.symm⟩
    · exact ⟨a,e,rfl⟩
  by_cases ab : v 0 = v 1
  · exact pair 0 1 (by decide) ab
  by_cases ac : v 0 = v 2
  · exact pair 0 2 (by decide) ac
  apply pair 1 2 (by decide)
  cases ha : v 0 <;> cases hb : v 1 <;> cases hc : v 2 <;> simp_all

theorem exceptMost {t : Trace I} {P : Nat} (h : total t ≤ P) :
    ∃ k, ∀ i, i ≠ k → (t i).length ≤ P/2 := by
  unfold total at h
  by_cases h0 : P/2 < (t 0).length
  · refine ⟨0,fun i ne => ?_⟩
    rcases casesR i with e | e | e <;> subst i <;> first | exact False.elim (ne rfl) | omega
  by_cases h1 : P/2 < (t 1).length
  · refine ⟨1,fun i ne => ?_⟩
    rcases casesR i with e | e | e <;> subst i <;> first | exact False.elim (ne rfl) | omega
  refine ⟨2,fun i ne => ?_⟩
  rcases casesR i with e | e | e <;> subst i <;> first | exact False.elim (ne rfl) | omega

theorem stable_sub {h : History W} {pool sub : Pools W}
    (old : Stable h pool) (smaller : ∀ i, sub i ⊆ pool i) : Stable h sub := by
  intro f b recorded k
  obtain ⟨i,ne,yes⟩ := old f b recorded k
  exact ⟨i,ne,fun w hw => yes w (smaller i hw)⟩

-- Restore the most inspected role to its digit fiber. The recorded
-- answers have surviving witnesses even after this restoration.
theorem finishPath {U ban : List W} {get : Get W I} {t : Trace I} {pool : Pools W}
    {Q P L a : Nat} {h : History W}
    (size : L * 2^(Q+P/2) < U.length)
    (fibers : Fibers U get P L)
    (queries : a ≤ Q) (reads : total t ≤ P) (tests : ban.length ≤ L)
    (ok : Ready U get t pool a) (old : Stable h pool) :
    ∃ (x : R → W) (r : Rule W),
      (∀ i, x i ∈ U ∧ x i ∉ ban ∧ Holds (get i) (t i) (x i)) ∧
      Extends h r ∧ Legal x r := by
  classical
  obtain ⟨k,small⟩ := exceptMost reads
  have pick : ∀ i, ∃ w ∈ U, w ∉ ban ∧ Holds (get i) (t i) w ∧ (i ≠ k → w ∈ pool i) := by
    intro i
    obtain ⟨nd,sub,seen,big⟩ := ok i
    by_cases e : i = k
    · have pos : 0 < (pool i).length := by
        apply Classical.byContradiction
        intro low
        have z : (pool i).length = 0 := by omega
        rw [z,Nat.zero_mul] at big
        omega
      obtain ⟨u,hu⟩ := List.exists_mem_of_ne_nil (pool i) (List.ne_nil_of_length_pos pos)
      have few : (t i).length ≤ P := by
        unfold total at reads
        rcases casesR i with eq | eq | eq <;> rw [eq] <;> omega
      obtain ⟨w,wu,good,off⟩ := fibers i (t i) few ⟨u,sub hu,seen u hu⟩ ban tests
      exact ⟨w,wu,off,good,fun ne => False.elim (ne e)⟩
    · have low := small i e
      have cnt : ban.length < (pool i).length := by
        apply Classical.byContradiction
        intro hle
        have weak : (pool i).length ≤ L := by omega
        have cost := Nat.mul_le_mul weak (Nat.pow_le_pow_right (by decide : 0 < 2)
          (Nat.add_le_add queries low))
        exact Nat.not_lt.mpr (Nat.le_trans big cost) size
      obtain ⟨w,hw,off⟩ := avoid nd cnt
      exact ⟨w,sub hw,off,seen w hw,fun _ => hw⟩
  let x := fun i => Classical.choose (pick i)
  have info : ∀ i, x i ∈ U ∧ x i ∉ ban ∧ Holds (get i) (t i) (x i) ∧
      (i ≠ k → x i ∈ pool i) := fun i => Classical.choose_spec (pick i)
  let r : Rule W := fun f => (h f).getD (f 0 (x 0))
  refine ⟨x,r,fun i => ⟨(info i).1,(info i).2.1,(info i).2.2.1⟩,?_,?_⟩
  · intro f b e
    simp [r,e]
  · intro f
    cases e : h f with
    | none => exact ⟨0,by simp [r,e]⟩
    | some b =>
      obtain ⟨i,ne,forced⟩ := old f b e k
      exact ⟨i,by simpa [r,e] using forced (x i) ((info i).2.2.2 ne)⟩

def addRead (t : Trace I) (i : R) (j : I) (b : Bool) : Trace I :=
  fun k => if k = i then (j,b)::t k else t k

theorem more (t : Trace I) (i : R) (j : I) (b : Bool) :
    total (addRead t i j b) = total t + 1 := by
  rcases casesR i with e | e | e <;> subst i <;>
    simp [total,addRead,show (0:R) ≠ 1 by decide,show (0:R) ≠ 2 by decide,
      show (1:R) ≠ 0 by decide,show (2:R) ≠ 0 by decide,show (1:R) ≠ 2 by decide,
      show (2:R) ≠ 1 by decide] <;> omega

theorem nextRead {U : List W} {get : Get W I} {t : Trace I} {pool : Pools W}
    {a : Nat} (ready : Ready U get t pool a) (i : R) (j : I) :
    ∃ (b : Bool) (s : Pools W),
      Ready U get (addRead t i j b) s a ∧ ∀ k, s k ⊆ pool k := by
  obtain ⟨b,ys,sm,sz,yes⟩ := half (get i j) (pool i)
  let s : Pools W := fun k => if k = i then ys else pool k
  refine ⟨b,s,?_,?_⟩
  · intro k
    by_cases e : k = i
    · subst k
      obtain ⟨nd,sub,track,big⟩ := ready i
      simp only [s,addRead,if_pos rfl,List.length_cons,← Nat.add_assoc]
      refine ⟨nd.sublist sm,fun _ hw => sub (sm.subset hw),?_,doubling big sz⟩
      intro w hw d hd
      rcases List.mem_cons.mp hd with eq | mem
      · subst d; exact yes w hw
      · exact track w (sm.subset hw) d mem
    · simpa only [s,addRead,if_neg e] using ready k
  · intro k
    by_cases e : k = i
    · subst k; simpa only [s,if_pos rfl] using sm.subset
    · simp [s,e]

theorem nextCall {U : List W} {get : Get W I} {t : Trace I} {pool : Pools W}
    {a : Nat} (ready : Ready U get t pool a) (f : Label W) :
    ∃ (b : Bool) (s : Pools W), Ready U get t s (a+1) ∧
      (∀ i, s i ⊆ pool i) ∧ ∀ k, ∃ i, i ≠ k ∧ ∀ w ∈ s i, f i w = b := by
  classical
  let v := fun i => Classical.choose (half (f i) (pool i))
  let s := fun i => Classical.choose (Classical.choose_spec (half (f i) (pool i)))
  have prop : ∀ i, (s i).Sublist (pool i) ∧ (pool i).length ≤ (s i).length * 2 ∧
      ∀ w ∈ s i, f i w = v i := fun i =>
    Classical.choose_spec (Classical.choose_spec (half (f i) (pool i)))
  obtain ⟨b,win⟩ := omitOne v
  refine ⟨b,s,?_,fun i => (prop i).1.subset,?_⟩
  · intro i
    obtain ⟨nd,sub,track,big⟩ := ready i
    obtain ⟨sm,sz,_⟩ := prop i
    refine ⟨nd.sublist sm,fun _ hw => sub (sm.subset hw),
      fun w hw => track w (sm.subset hw),?_⟩
    rw [show a+1+(t i).length = a+(t i).length+1 by omega]
    exact doubling big sz
  · intro k
    obtain ⟨i,ne,e⟩ := win k
    exact ⟨i,ne,fun w hw => ((prop i).2.2 w hw).trans e⟩

theorem adverse {U : List W} {get : Get W I} {Q P L q p v : Nat}
    (size : L * 2^(Q+P/2) < U.length)
    (fibers : Fibers U get P L) (tree : Tree W I q p v)
    (a : Nat) (t : Trace I) (pool : Pools W) (ban : List W) (h : History W)
    (queries : a+q ≤ Q) (reads : total t+p ≤ P) (tests : ban.length+v ≤ L)
    (ready : Ready U get t pool a) (old : Stable h pool) :
    ∃ (x : R → W) (r : Rule W),
      (∀ i, x i ∈ U ∧ x i ∉ ban ∧ Holds (get i) (t i) (x i)) ∧
      Extends h r ∧ Legal x r ∧ Miss get x r tree := by
  classical
  induction tree generalizing a t pool ban h with
  | stop =>
    obtain ⟨x,r,info,ext,leg⟩ := finishPath (ban := ban) size fibers
      (by omega) (by omega) (by omega) ready old
    exact ⟨x,r,info,ext,leg,trivial⟩
  | attempt i y no ih =>
    obtain ⟨x,r,info,ext,leg,fail⟩ :=
      ih a t pool (y::ban) h queries reads (by rw [List.length_cons]; omega) ready old
    refine ⟨x,r,fun k => ⟨(info k).1,?_,(info k).2.2⟩,ext,leg,?_,fail⟩
    · exact fun hb => (info k).2.1 (List.mem_cons_of_mem _ hb)
    · exact fun e => (info i).2.1 (List.mem_cons.mpr (.inl e))
  | readBit i j next ih =>
    obtain ⟨b,s,ok,sub⟩ := nextRead ready i j
    obtain ⟨x,r,info,ext,leg,fail⟩ := ih b a (addRead t i j b) s ban h
      queries (by rw [more]; omega) tests ok (stable_sub old sub)
    have noted : get i j (x i) = b := (info i).2.2 (j,b) (by simp [addRead])
    refine ⟨x,r,?_,ext,leg,?_⟩
    · intro k
      refine ⟨(info k).1,(info k).2.1,?_⟩
      intro d hd
      apply (info k).2.2
      by_cases eq : k = i
      · subst k; simp [addRead,hd]
      · simp [addRead,eq,hd]
    · simpa only [Miss,noted] using fail
  | ask f next ih =>
    cases e : h f with
    | some b =>
      obtain ⟨x,r,info,ext,leg,fail⟩ :=
        ih b a t pool ban h (by omega) reads tests ready old
      refine ⟨x,r,info,ext,leg,?_⟩
      simpa only [Miss,ext f b e] using fail
    | none =>
      obtain ⟨b,s,ok,sub,win⟩ := nextCall ready f
      let hh := fun g => if g = f then some b else h g
      have fresh : Stable hh s := by
        intro g y recorded
        by_cases eq : g = f
        · subst g
          have byv : b = y := by simpa [hh] using recorded
          exact byv ▸ win
        · exact stable_sub old sub g y (by simpa [hh,eq] using recorded)
      obtain ⟨x,r,info,ext,leg,fail⟩ :=
        ih b (a+1) t s ban hh (by omega) reads tests ok fresh
      refine ⟨x,r,info,?_,leg,?_⟩
      · intro g y recorded
        have ne : g ≠ f := fun eq => by subst g; simp [e] at recorded
        exact ext g y (by simp [hh,ne,recorded])
      · have reply : r f = b := ext f b (by simp [hh])
        simpa only [Miss,reply] using fail

theorem obstruction {U : List W} {get : Get W I} {Q P L : Nat}
    (dist : U.Nodup) (size : L * 2^(Q+P/2) < U.length)
    (fibers : Fibers U get P L) (tree : Tree W I Q P L) :
    ∃ (x : R → W) (r : Rule W), (∀ i, x i ∈ U) ∧ Legal x r ∧ Miss get x r tree := by
  have initial : Ready U get (fun _ => []) (fun _ => U) 0 := by
    intro i
    exact ⟨dist,fun _ hx => hx,by simp [Holds],by simp⟩
  obtain ⟨x,r,info,_,legal,fail⟩ :=
    adverse size fibers tree 0 (fun _ => []) (fun _ => U) [] (fun _ => none)
      (by simp) (by simp [total]) (by simp) initial (by simp [Stable])
  exact ⟨x,r,fun i => (info i).1,legal,fail⟩

#print axioms finishPath
#print axioms nextRead
#print axioms nextCall
#print axioms obstruction

end TwoWitnesses
