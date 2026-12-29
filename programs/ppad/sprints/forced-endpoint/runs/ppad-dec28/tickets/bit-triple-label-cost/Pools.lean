import Std

/- A deterministic strategy may branch on arbitrary Boolean questions and
   attempt names at any point. A successful test terminates immediately.
   All names including final proposals are charged. -/
namespace TriplePools
variable {W : Type}
abbrev Question (W : Type) := W → Bool
abbrev Record (W : Type) := Question W → Option Bool
abbrev Rule (W : Type) := Question W → Bool

inductive Tree (W : Type) : Nat → Nat → Type where
  | stop {q v} : Tree W q v
  | ask {q v} (f : Question W) (next : Bool → Tree W q v) : Tree W (q+1) v
  | tryName {q v} (x : W) (no : Tree W q v) : Tree W q (v+1)

def Failure (s : List W) (r : Rule W) : {q v : Nat} → Tree W q v → Prop
  | _, _, .stop => True
  | _, _, .ask f next => Failure s r (next (r f))
  | _, _, .tryName x no => x ∉ s ∧ Failure s r no

def Legal (s : List W) (r : Rule W) : Prop :=
  ∀ f, ∃ w ∈ s, f w = r f

def Outside (s ban : List W) : Prop := ∀ w ∈ s, w ∉ ban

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

theorem enlarge {U xs ban : List W} {k : Nat} (dist : U.Nodup)
    (room : ban.length + k ≤ U.length) (nd : xs.Nodup) (sub : xs ⊆ U)
    (away : Outside xs ban) (size : xs.length ≤ k) :
    ∃ s : List W, s.Nodup ∧ s ⊆ U ∧ Outside s ban ∧ s.length = k ∧ xs ⊆ s := by
  suffices h : ∀ t, xs.length + t = k →
      ∃ s : List W, s.Nodup ∧ s ⊆ U ∧ Outside s ban ∧ s.length = k ∧ xs ⊆ s from
    h (k-xs.length) (by omega)
  intro t
  induction t generalizing xs with
  | zero =>
    intro eq
    exact ⟨xs,nd,sub,away,by omega,fun _ h => h⟩
  | succ t ih =>
    intro eq
    obtain ⟨w, wu, fresh⟩ := avoid (ban := ban ++ xs) dist (by rw [List.length_append]; omega)
    have off : w ∉ xs := fun h => fresh (List.mem_append.mpr (Or.inr h))
    have wb : w ∉ ban := fun h => fresh (List.mem_append.mpr (Or.inl h))
    have low : w :: xs ⊆ U := by
      intro z hz
      rcases List.mem_cons.mp hz with e | mem
      · exact e ▸ wu
      · exact sub mem
    have ok : Outside (w :: xs) ban := by
      intro z hz
      rcases List.mem_cons.mp hz with e | mem
      · exact e ▸ wb
      · exact away z mem
    obtain ⟨s,sd,su,so,sk,sx⟩ := ih (List.nodup_cons.mpr ⟨off,nd⟩) low ok
      (by simp only [List.length_cons]; omega) (by simp only [List.length_cons]; omega)
    exact ⟨s,sd,su,so,sk,fun _ h => sx (List.mem_cons_of_mem w h)⟩

abbrev Pool (W : Type) := List W × Nat
def budget : List (Pool W) → Nat
  | [] => 0
  | (_,t)::ps => t + budget ps

def Large (U : List W) (L : Nat) (ps : List (Pool W)) : Prop :=
  ∀ p ∈ ps, p.1.Nodup ∧ p.1 ⊆ U ∧ L * 2^p.2 < p.1.length

def Meets (s : List W) (ps : List (Pool W)) : Prop :=
  ∀ p ∈ ps, ∃ x ∈ s, x ∈ p.1

theorem representatives {U ban : List W} {L : Nat} {ps : List (Pool W)}
    (large : Large U L ps) (short : ban.length ≤ L) :
    ∃ s : List W, s.Nodup ∧ s ⊆ U ∧ Outside s ban ∧
      s.length ≤ ps.length ∧ Meets s ps := by
  classical
  induction ps with
  | nil => exact ⟨[], by simp [Outside, Meets]⟩
  | cons p ps ih =>
    obtain ⟨nd,sub,big⟩ := large p (List.mem_cons_self ..)
    have power : L * 1 ≤ L * 2^p.2 :=
      Nat.mul_le_mul_left _ (Nat.pow_pos (by decide))
    obtain ⟨x,hx,xb⟩ := avoid (ban := ban) nd (by omega)
    obtain ⟨s,sd,su,so,sl,sm⟩ := ih (fun t ht => large t (List.mem_cons_of_mem p ht))
    by_cases h : x ∈ s
    · refine ⟨s,sd,su,so,by simp only [List.length_cons]; omega,?_⟩
      intro t ht
      rcases List.mem_cons.mp ht with e | mem
      · subst t; exact ⟨x,h,hx⟩
      · exact sm t mem
    · refine ⟨x::s,List.nodup_cons.mpr ⟨h,sd⟩,?_,?_,by simp only [List.length_cons]; omega,?_⟩
      · intro y hy
        rcases List.mem_cons.mp hy with e | mem
        · subst y; exact sub hx
        · exact su mem
      · intro y hy
        rcases List.mem_cons.mp hy with e | mem
        · subst y; exact xb
        · exact so y mem
      · intro t ht
        rcases List.mem_cons.mp ht with e | mem
        · subst t; exact ⟨x,List.mem_cons_self ..,hx⟩
        · obtain ⟨y,ys,yt⟩ := sm t mem
          exact ⟨y,List.mem_cons_of_mem _ ys,yt⟩

def cut (f : Question W) (b : Bool) (xs : List W) := xs.filter (fun x => f x == b)

theorem halves (f : Question W) (xs : List W) :
    (cut f false xs).length + (cut f true xs).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    unfold cut at *
    simp at ih
    cases h : f x <;> simp [List.filter_cons,h] <;> omega

theorem restrict {U : List W} {L : Nat} {ps : List (Pool W)}
    (large : Large U L ps) (pos : 0 < budget ps) (f : Question W) :
    ∃ (b : Bool) (rs : List (Pool W)), Large U L rs ∧ rs.length = ps.length ∧
      budget ps = budget rs + 1 ∧
      ∀ s, Meets s rs → Meets s ps ∧ ∃ w ∈ s, f w = b := by
  induction ps with
  | nil => simp [budget] at pos
  | cons p ps ih =>
    obtain ⟨xs,t⟩ := p
    have head := large (xs,t) (List.mem_cons_self ..)
    have tail : Large U L ps := fun p h => large p (List.mem_cons_of_mem _ h)
    cases t with
    | zero =>
      obtain ⟨b,rs,ok,len,cost,prop⟩ := ih tail (by simpa [budget] using pos)
      refine ⟨b,(xs,0)::rs,?_,by simp [len],by simp [budget,cost],?_⟩
      · intro p hp
        rcases List.mem_cons.mp hp with e | mem
        · subst p; exact head
        · exact ok p mem
      · intro s h
        obtain ⟨met,hit⟩ := prop s (fun p hp => h p (List.mem_cons_of_mem _ hp))
        refine ⟨?_,hit⟩
        intro p hp
        rcases List.mem_cons.mp hp with e | mem
        · subst p; exact h _ (List.mem_cons_self ..)
        · exact met p mem
    | succ t =>
      obtain ⟨nd,sub,big⟩ := head
      change L * 2^(t+1) < xs.length at big
      rw [Nat.pow_succ, ← Nat.mul_assoc] at big
      have pick : ∃ b, L * 2^t < (cut f b xs).length := by
        have cnt := halves f xs
        by_cases a : L * 2^t < (cut f false xs).length
        · exact ⟨false,a⟩
        · exact ⟨true,by omega⟩
      obtain ⟨b,hb⟩ := pick
      refine ⟨b,(cut f b xs,t)::ps,?_,rfl,by simp only [budget]; omega,?_⟩
      · intro p hp
        rcases List.mem_cons.mp hp with e | mem
        · subst p
          exact ⟨nd.sublist List.filter_sublist, fun _ h => sub (List.mem_filter.mp h).1,hb⟩
        · exact tail p mem
      · intro s h
        obtain ⟨x,hx,ok⟩ := h _ (List.mem_cons_self ..)
        have he := List.mem_filter.mp ok
        refine ⟨?_,x,hx,beq_iff_eq.mp he.2⟩
        intro p hp
        rcases List.mem_cons.mp hp with e | mem
        · subst p; exact ⟨x,hx,he.1⟩
        · exact h p (List.mem_cons_of_mem _ mem)


def Keeps (hist : Record W) (ps : List (Pool W)) : Prop :=
  ∀ s, Meets s ps → ∀ f b, hist f = some b → ∃ x ∈ s, f x = b

def Extends (hist : Record W) (r : Rule W) : Prop :=
  ∀ f b, hist f = some b → r f = b

theorem adverse {U : List W} {k L q v : Nat} (dist : U.Nodup)
    (positive : 0 < k) (room : L + k ≤ U.length)
    (tree : Tree W q v) (ban : List W) (ps : List (Pool W)) (hist : Record W)
    (left : ban.length + v ≤ L) (large : Large U L ps) (num : ps.length = k)
    (time : q ≤ budget ps) (old : Keeps hist ps) :
    ∃ (s : List W) (r : Rule W), s.Nodup ∧ s ⊆ U ∧ s.length = k ∧
      Outside s ban ∧ Extends hist r ∧ Legal s r ∧ Failure s r tree := by
  classical
  induction tree generalizing ban ps hist with
  | @stop q v =>
    obtain ⟨xs,nd,sub,off,len,meets⟩ := representatives large (ban := ban) (by omega)
    obtain ⟨s,sd,su,so,sk,sub'⟩ := enlarge (ban := ban) (k := k) dist (by omega)
      nd sub off (by omega)
    have keep : Meets s ps := by
      intro p hp
      obtain ⟨x,hx,xp⟩ := meets p hp
      exact ⟨x,sub' hx,xp⟩
    have nonempty : s ≠ [] := by intro e; simp [e] at sk; omega
    let x := s.head nonempty
    let r := fun f => (hist f).getD (f x)
    refine ⟨s,r,sd,su,sk,so,?_,?_,trivial⟩
    · intro f b he
      simp [r,he]
    · intro f
      cases h : hist f with
      | none => exact ⟨x,List.head_mem nonempty,by simp [r,h]⟩
      | some b => simpa [r,h] using old s keep f b h
  | tryName x no ih =>
    obtain ⟨s,r,sd,su,sk,so,ext,legal,fail⟩ :=
      ih (x::ban) ps hist (by rw [List.length_cons]; omega) large num time old
    refine ⟨s,r,sd,su,sk,fun w hw hb => so w hw (List.mem_cons_of_mem x hb),ext,legal,?_⟩
    exact ⟨fun hx => so _ hx (List.mem_cons_self ..),fail⟩
  | ask f next ih =>
    cases h : hist f with
    | some b =>
      obtain ⟨s,r,sd,su,sk,so,ext,legal,fail⟩ :=
        ih b ban ps hist left large num (by omega) old
      refine ⟨s,r,sd,su,sk,so,ext,legal,?_⟩
      simpa only [Failure, ext f b h] using fail
    | none =>
      obtain ⟨b,rs,ok,len,cost,prop⟩ := restrict large (by omega) f
      let hs := fun g => if g = f then some b else hist g
      have fresh : Keeps hs rs := by
        intro s meet g c hc
        obtain ⟨before,hit⟩ := prop s meet
        by_cases e : g = f
        · subst g
          have same : b = c := by simpa [hs] using hc
          exact same ▸ hit
        · exact old s before g c (by simpa [hs,e] using hc)
      obtain ⟨s,r,sd,su,sk,so,ext,legal,fail⟩ :=
        ih b ban rs hs left ok (by omega) (by omega) fresh
      refine ⟨s,r,sd,su,sk,so,?_,legal,?_⟩
      · intro g c hc
        have neq : g ≠ f := by intro e; subst g; simp [h] at hc
        exact ext g c (by simp [hs,neq,hc])
      · have ans : r f = b := ext f b (by simp [hs])
        simpa only [Failure,ans] using fail

theorem obstruction {U : List W} {k L q t : Nat} (dist : U.Nodup)
    (positive : 0 < k) (room : L + k ≤ U.length)
    (short : L * 2^t < U.length) (calls : q ≤ k*t) (tree : Tree W q L) :
    ∃ (s : List W) (r : Rule W), s.Nodup ∧ s ⊆ U ∧ s.length = k ∧
      Legal s r ∧ Failure s r tree := by
  let ps : List (Pool W) := List.replicate k (U,t)
  have count (i : Nat) : budget (List.replicate i (U,t)) = i*t := by
    induction i with
    | zero => simp [budget]
    | succ i ih => rw [List.replicate_succ,budget,ih,Nat.succ_mul,Nat.add_comm]
  have large : Large U L ps := by
    intro p hp
    have eq := (List.mem_replicate.mp hp).2
    subst p
    exact ⟨dist,fun _ h => h,short⟩
  obtain ⟨s,r,sd,su,sk,_,_,legal,fail⟩ :=
    adverse dist positive room tree [] ps (fun _ => none) (by simp) large
      (by simp [ps]) (by simpa [ps,count] using calls)
      (by intro _ _ _ _ h; cases h)
  exact ⟨s,r,sd,su,sk,legal,fail⟩

#print axioms representatives
#print axioms restrict
#print axioms adverse
#print axioms obstruction

end TriplePools
