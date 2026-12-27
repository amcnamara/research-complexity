import Paths

/-! Union ranks replace depths. A rank can be missing even immediately
before a pivot. One phase can be lost per missing rank. Uniqueness
applies also when the requested cell was never queried. -/

namespace PartialRead.Paths
open Finset
open scoped Classical
noncomputable section
variable {I V : Type} [DecidableEq I] {n L s k : ℕ} (P : Paths n L s I V)

structure First (F r : ℕ) (x : I → Bool) (i : I) (v : V) : Prop where
  lt : P.rank v < L
  ok : P.rank v ∉ P.H x i
  table : P.rank v ∉ P.A x i
  atV : P.visit x i (P.rank v) = v
  first : ∀ a < P.rank v, a ∉ P.H x i → a % F = r →
    ∃ y ∈ P.A x i, a ≤ y ∧ y < P.rank v

def cuts (v w : V) := P.read w \ P.read v
def hit (F r : ℕ) (x : I → Bool) (i : I) (v : V) : Prop :=
  P.First F r x i v ∧ i ∈ P.cuts v (P.leave x v)

variable {P} {F r : ℕ} {x : I → Bool} {i : I} {v : V}

theorem First.exit (h : P.First F r x i v) :
    let w := P.leave x v
    let t := P.rank w
    P.rank v < t ∧ t ≤ L ∧ t ∉ P.H x i ∧ P.visit x i t = w ∧ (t = L ∨ t ∈ P.A x i) ∧
      ∀ y ∈ P.A x i, P.rank v ≤ y → t ≤ y := by
  have e := P.segment x i _ h.lt h.ok h.table
  dsimp only at e
  rw [h.atV] at e
  exact e

theorem rank_le {u : V} (hv : P.rank v % F = r)
    (a : P.hit F r x i u) (b : P.hit F r x i v) : P.rank u ≤ P.rank v := by
  by_contra! h
  obtain ⟨j, hj, hlow, hhi⟩ := a.1.first _ h b.1.ok hv
  obtain ⟨_, _, good, reach, _, lo⟩ := b.1.exit
  have sub := (P.progress x i _ _ ((lo j hj hlow).trans hhi.le) good a.1.ok).1
  rw [reach, a.1.atV] at sub
  exact (mem_sdiff.mp a.2).2 (sub (mem_sdiff.mp b.2).1)

theorem unique {u : V} (hu : P.rank u % F = r) (hv : P.rank v % F = r)
    (a : P.hit F r x i u) (b : P.hit F r x i v) : u = v := by
  have eq := Nat.le_antisymm (rank_le hv a b) (rank_le hu b a)
  exact a.1.atV.symm.trans ((congrArg (P.visit x i) eq).trans b.1.atV)

theorem skip_hit {y : I → Bool} (dead : ¬ P.live x i)
    (out : ∀ j, j ≠ i → x j = y j) (h : P.hit F r x i v) : P.hit F r y i v := by
  obtain ⟨_, _, holes, addr, paths⟩ := P.skip x y i dead out
  have hh : P.First F r y i v := by
    rcases h.1 with ⟨lt,ok,table,atV,first⟩
    exact ⟨lt,holes ▸ ok,addr ▸ table,paths ▸ atV,by rw [← holes, ← addr]; exact first⟩
  obtain ⟨lx,tx,_,vx,ax,nx⟩ := h.1.exit
  obtain ⟨ly,ty,_,vy,ay,ny⟩ := hh.exit
  have xy : P.rank (P.leave x v) ≤ P.rank (P.leave y v) := by
    rcases ay with eq|ay
    · omega
    exact nx _ (addr ▸ ay) ly.le
  have yx : P.rank (P.leave y v) ≤ P.rank (P.leave x v) := by
    rcases ax with eq|ax
    · omega
    exact ny _ (addr ▸ ax) lx.le
  rw [paths, Nat.le_antisymm xy yx, vy] at vx
  exact ⟨hh, by rw [vx]; exact h.2⟩

variable (P) [Fintype V]
def grid (F r : ℕ) := univ.filter fun v => P.rank v % F = r
def assigned (F r : ℕ) (x : I → Bool) (i : I) := ∃ v ∈ P.grid F r, P.hit F r x i v

theorem captured (live : P.live x i) (t : ℕ) (ht : t ≤ P.p x i) (ok : t ∉ P.H x i)
    (hg : t % F = r) (quiet : ∀ a ∈ P.A x i, t ≤ a → P.p x i < a) :
    P.assigned F r x i := by
  let p := P.p x i
  let S := (range (p+1)).filter fun b =>
    b ∉ P.H x i ∧ b % F = r ∧ ∀ a ∈ P.A x i, b ≤ a → p < a
  have htS : t ∈ S := mem_filter.mpr ⟨mem_range.mpr (Nat.lt_succ_of_le ht), ok, hg, quiet⟩
  have hn : S.Nonempty := ⟨_, htS⟩
  let a := S.min' hn
  have ha : a ∈ S := S.min'_mem hn
  obtain ⟨hd, visit, eq, clean⟩ := mem_filter.mp ha
  have hap : a ≤ p := Nat.le_of_lt_succ (mem_range.mp hd)
  have hp : p < L := (P.pivot x i live).1
  have hal := hap.trans_lt hp
  let v := P.visit x i a
  have rv : P.rank v = a := P.ranked x i a hal.le visit
  have first : P.First F r x i v := by
    refine ⟨rv ▸ hal,rv ▸ visit,?_,by rw [rv],?_⟩
    · rw [rv]
      exact fun b => (not_lt.mpr hap) (clean _ b le_rfl)
    rw [rv]
    intro u hu gu mod
    by_contra! bad
    have um : u ∈ S := mem_filter.mpr ⟨mem_range.mpr (by omega),gu,mod,fun b hb l =>
      clean b hb (bad b hb l)⟩
    exact (not_le.mpr hu) (S.min'_le u um)
  obtain ⟨lt,_,valid,reach,last,_⟩ := first.exit
  refine ⟨v,mem_filter.mpr ⟨mem_univ _,by rw [rv,eq]⟩,first,mem_sdiff.mpr ⟨?_,?_⟩⟩
  · rw [← reach, P.seen x i live _ valid]
    rcases last with he|ad
    · exact hp.trans_eq he.symm
    exact clean _ ad (rv ▸ lt.le)
  exact (P.seen x i live a visit).not.mpr (not_lt.mpr hap)

theorem lost (hr : r < 2^(n-k)) (live : P.live x i) (late : ¬ P.early k x i)
    (miss : ¬ P.assigned (2^(n-k)) r x i) :
    r ∈ (P.H x i).image (· % 2^(n-k)) := by
  let F := 2^(n-k)
  let p := P.p x i
  let t := r + F * ((p-r)/F)
  have h := Nat.mod_add_div (p-r) F
  have hm := Nat.mod_lt (p-r) (show 0 < F from Nat.two_pow_pos _)
  have hp : F ≤ p := le_of_not_gt fun lt => late ⟨live,Or.inl lt⟩
  change r < F at hr
  have lo : t ≤ p ∧ p < t+F := by unfold t; omega
  have hg : t % F = r := by unfold t; rw [Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt hr]
  by_cases bad : t ∈ P.H x i
  · exact mem_image.mpr ⟨t,bad,hg⟩
  refine False.elim (miss (P.captured live t lo.1 bad hg ?_))
  intro a ha hat
  have ne : p ≠ a := fun eq => (P.pivot x i live).2 (show p ∈ P.A x i from eq ▸ ha)
  change p < a
  apply lt_of_not_ge
  intro ge
  exact late ⟨live,Or.inr ⟨a,ha,lt_of_le_of_ne ge ne.symm,show p ≤ a+F by omega⟩⟩

#print axioms unique
#print axioms skip_hit
#print axioms lost
end
end PartialRead.Paths
